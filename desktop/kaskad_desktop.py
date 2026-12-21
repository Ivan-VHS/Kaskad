"""Kaskad desktop workbench for exact finite K3 operations.

The interface exposes only operations provided by the canonical kaskad_k3
package. Session history is intentionally volatile; research claims and proof
records remain in the repository's canonical data store.
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SOURCE_ROOT / "src"))
sys.path.insert(0, str(_SOURCE_ROOT / "design-system"))
from concept_tk import apply_concept_tk

from kaskad_k3 import (  # noqa: E402
    add,
    compare,
    format_k3,
    k3_depth,
    multiply,
    parse_k3,
    subtract,
    to_groups,
    valuation_1000,
)


_UI_PREFERENCES_VERSION = 1


def _ui_preferences_path() -> Path:
    if os.name == "nt":
        root = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        root = Path.home() / "Library" / "Application Support"
    else:
        root = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return root / "Ivan-VHS" / "Kaskad" / "ui-preferences.json"


def _load_ui_preferences() -> dict[str, object]:
    defaults: dict[str, object] = {"version": _UI_PREFERENCES_VERSION, "theme": "dark", "font_size": 10}
    try:
        data = json.loads(_ui_preferences_path().read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("version") != _UI_PREFERENCES_VERSION:
            return defaults
        if data.get("theme") in {"dark", "paper"}:
            defaults["theme"] = data["theme"]
        font_size = data.get("font_size")
        if isinstance(font_size, int) and not isinstance(font_size, bool) and 9 <= font_size <= 16:
            defaults["font_size"] = font_size
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        pass
    return defaults


def _save_ui_preferences(preferences: dict[str, object]) -> bool:
    path = _ui_preferences_path()
    temporary: Path | None = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", prefix=".kaskad-ui-", suffix=".tmp",
            dir=path.parent, delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(preferences, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        temporary = None
        return True
    except OSError:
        return False
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass


class KaskadWorkbench(tk.Tk):
    """Exact K3 calculator and read-only session inspector."""

    def __init__(self) -> None:
        _set_windows_dpi_awareness()
        super().__init__()
        self.title("Kaskad · K3 Research Workbench")
        self.geometry("980x680")
        self.minsize(760, 520)
        self._ui_preferences = _load_ui_preferences()
        self._theme_mode = str(self._ui_preferences["theme"])
        self._font_size = int(self._ui_preferences["font_size"])
        self._apply_ivhs_theme()

        self.left_value = tk.StringVar(value="1k1")
        self.right_value = tk.StringVar(value="999")
        self.operation = tk.StringVar(value="add")
        self.result_text = tk.StringVar(value="Enter two canonical K3 integers and calculate.")
        self.status_text = tk.StringVar(value="Ready · exact finite operations · local session")
        self.history: list[dict[str, object]] = []
        self.history_records: dict[str, dict[str, object]] = {}
        self._history_counter = 0
        self.last_result: dict[str, object] | None = None

        self._build_menu()
        self._build()
        self.bind("<Control-Return>", self._calculate_shortcut)
        self.bind("<Control-l>", self._clear_inputs_shortcut)
        self.bind("<Control-Shift-c>", self._copy_shortcut)
        self.bind("<Escape>", self._clear_selection_shortcut)

    def _apply_ivhs_theme(self) -> None:
        """Apply Kaskad's jade/obsidian research identity within the shared 2027 grammar."""
        palette = {
            "page": "#10131A",
            "surface": "#252B34",
            "raised": "#303844",
            "inset": "#0B0E13",
            "text": "#F6F5F2",
            "secondary": "#D8D7DE",
            "muted": "#A9ADB4",
            "border": "#4B535D",
            "jade": "#247A60",
            "jade_light": "#8BC8A6",
            "gold": "#D8AD58",
            "red": "#B83A45",
            "selection": "#183E34",
        }
        self._ui_palette = palette
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", self._font_size))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", background=palette["page"], foreground=palette["text"], font=("Segoe UI", 10))
        style.configure("TFrame", background=palette["page"])
        style.configure("Panel.TFrame", background=palette["surface"], borderwidth=1, relief="solid")
        style.configure("TLabel", background=palette["page"], foreground=palette["text"])
        style.configure("Title.TLabel", background=palette["page"], foreground=palette["text"], font=("Segoe UI Semibold", 24))
        style.configure("Eyebrow.TLabel", background=palette["page"], foreground=palette["jade_light"], font=("Cascadia Mono", 9, "bold"))
        style.configure("Muted.TLabel", background=palette["page"], foreground=palette["muted"], font=("Segoe UI", 9))
        style.configure("TLabelFrame", background=palette["surface"], foreground=palette["gold"], bordercolor=palette["border"], relief="solid")
        style.configure("TLabelFrame.Label", background=palette["surface"], foreground=palette["gold"], font=("Segoe UI Semibold", 9))
        style.configure("TButton", background=palette["raised"], foreground=palette["text"], bordercolor=palette["border"], lightcolor="#59636F", darkcolor="#080A0E", borderwidth=1, relief="raised", focusthickness=2, focuscolor=palette["jade_light"], padding=(12, 9))
        style.map("TButton", background=[("disabled", palette["surface"]), ("pressed", palette["selection"]), ("active", "#3B4652")], foreground=[("disabled", palette["muted"]), ("active", palette["jade_light"])], bordercolor=[("focus", palette["jade_light"]), ("active", palette["jade"])])
        style.configure("Accent.TButton", background=palette["jade"], foreground="#FFFFFF", bordercolor=palette["jade_light"], lightcolor=palette["jade_light"], darkcolor="#102A22", relief="raised", padding=(14, 10), font=("Segoe UI Semibold", 10))
        style.map("Accent.TButton", background=[("pressed", "#185B47"), ("active", "#2F8B6D")], foreground=[("disabled", palette["muted"]), ("!disabled", "#FFFFFF")])
        style.configure("TEntry", fieldbackground=palette["inset"], foreground=palette["text"], insertcolor=palette["jade_light"], bordercolor=palette["border"], padding=8)
        style.configure("TCombobox", fieldbackground=palette["inset"], background=palette["raised"], foreground=palette["text"], arrowcolor=palette["jade_light"], bordercolor=palette["border"], padding=7)
        style.map("TCombobox", fieldbackground=[("readonly", palette["inset"])], foreground=[("readonly", palette["text"])])
        style.configure("TNotebook", background=palette["page"], bordercolor=palette["border"])
        style.configure("TNotebook.Tab", background=palette["raised"], foreground=palette["secondary"], padding=(12, 7))
        style.map("TNotebook.Tab", background=[("selected", palette["active"])], foreground=[("selected", palette["accent"])])
        apply_concept_tk(self, style, "voxel")

        style.configure("Hero.TFrame", background=palette["surface"], borderwidth=1, bordercolor=palette["border"], relief="solid", padding=(18, 14))
        style.configure("Card.TFrame", background=palette["raised"], borderwidth=1, bordercolor=palette["border"], relief="solid", padding=(14, 12))
        style.configure("Toolbar.TFrame", background=palette["raised"], borderwidth=1, bordercolor=palette["border"], relief="raised", padding=(10, 8))
        style.configure("HeroTitle.TLabel", background=palette["surface"], foreground=palette["text"], font=("Segoe UI Semibold", 22))
        style.configure("Eyebrow.TLabel", background=palette["surface"], foreground=palette["accent"], font=("Cascadia Mono", 9, "bold"))
        style.configure("Section.TLabel", background=palette["surface"], foreground=palette["accent"], font=("Segoe UI Semibold", 11), padding=(2, 4))
        style.configure("Muted.TLabel", background=palette["surface"], foreground=palette["muted"], font=("Segoe UI", 9))
        style.configure("Status.TLabel", background=palette["raised"], foreground=palette["secondary"], font=("Cascadia Mono", 9), padding=(8, 5))
        style.configure("Result.TLabel", background=palette["raised"], foreground=palette["accent"], font=("Cascadia Mono", 14, "bold"), padding=(10, 8))
        style.configure("TButton", padding=(14, 9), relief="raised", focusthickness=2, focuscolor=palette["accent"], font=("Segoe UI Semibold", 10))
        style.map("TButton", relief=[("pressed", "sunken"), ("!pressed", "raised")])
        style.configure("TEntry", padding=(10, 8), borderwidth=1, relief="sunken")
        style.configure("TCombobox", padding=(9, 7), borderwidth=1, relief="sunken")
        style.configure("TLabelFrame", borderwidth=1, relief="solid", padding=(14, 12))
        style.configure("Treeview", rowheight=34, borderwidth=0, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", padding=(10, 8), font=("Segoe UI Semibold", 9))
        style.configure("TNotebook.Tab", padding=(16, 10), font=("Segoe UI Semibold", 9))
        style.configure("Vertical.TScrollbar", background=palette["raised"], troughcolor=palette["page"], bordercolor=palette["border"])


    def _build(self) -> None:
        palette = self._ui_palette
        page = ttk.Frame(self, padding=22)
        page.pack(fill="both", expand=True)
        hero = ttk.Frame(page, style="Hero.TFrame")
        hero.pack(fill="x", pady=(0, 16))
        ttk.Label(hero, text="KASKAD", style="HeroTitle.TLabel").pack(anchor="w")
        ttk.Label(hero, text="K3  /  EXACT FINITE ARITHMETIC  /  RESEARCH WORKBENCH", style="Eyebrow.TLabel").pack(anchor="w", pady=(6, 0))
        form = ttk.LabelFrame(page, text="OPERANDS  ·  INPUT", padding=16)
        form.pack(fill="x")
        ttk.Label(form, text="Left K3 value").grid(row=0, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.left_value, width=42).grid(row=1, column=0, sticky="ew", padx=(0, 14), pady=(4, 10))
        ttk.Label(form, text="Right K3 value").grid(row=0, column=1, sticky="w")
        ttk.Entry(form, textvariable=self.right_value, width=42).grid(row=1, column=1, sticky="ew", pady=(4, 10))
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)
        controls = ttk.Frame(form)
        controls.grid(row=2, column=0, columnspan=2, sticky="ew")
        ttk.Label(controls, text="Operation").pack(side="left")
        choices = ttk.Combobox(
            controls,
            textvariable=self.operation,
            state="readonly",
            width=16,
            values=("add", "subtract", "multiply", "compare"),
        )
        choices.pack(side="left", padx=(10, 14))
        ttk.Button(controls, text="Calculate exactly", command=self.calculate, style="Accent.TButton").pack(side="left")
        output = ttk.LabelFrame(page, text="RESULT  ·  EXACT REPRESENTATION", padding=16)
        output.pack(fill="both", expand=True, pady=(16, 0))
        ttk.Label(output, textvariable=self.result_text, style="Result.TLabel", wraplength=880).pack(anchor="w", fill="x")
        self.details = tk.Text(output, height=12, wrap="word", font=("Cascadia Mono", 10), state="disabled")
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(background="#0A0A0A", foreground="#FFFFFF", insertbackground="#FFE600", selectbackground="#CCA000", selectforeground="#0A0A0A", relief="flat", highlightthickness=1, highlightbackground="#4A4A4A", highlightcolor="#F7FF00")
        ttk.Label(
            page,
            text="EXACT INTEGER OPERATIONS ONLY  ·  COMPUTATIONAL RESULTS DO NOT REPLACE MATHEMATICAL PROOFS.",
            style="Muted.TLabel", wraplength=900,
        ).pack(anchor="w", pady=(12, 0))

        result_shell = ttk.LabelFrame(page, text="RESULT  /  FINITE VALUE", padding=16)
        result_shell.pack(fill="both", expand=True, pady=(14, 0))
        result_header = ttk.Frame(result_shell)
        result_header.pack(fill="x")
        ttk.Label(result_header, textvariable=self.result_text, font=("Cascadia Mono", 13, "bold"), wraplength=1000).pack(anchor="w")
        self.details = tk.Text(
            result_shell,
            height=12,
            wrap="word",
            font=("Cascadia Mono", 10),
            state="disabled",
            padx=12,
            pady=10,
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=palette["border"],
            highlightcolor=palette["jade_light"],
        )
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(
            background=palette["inset"],
            foreground=palette["text"],
            insertbackground=palette["jade_light"],
            selectbackground=palette["selection"],
            selectforeground=palette["jade_light"],
            relief="flat",
        )

        footer = ttk.Frame(page)
        footer.pack(fill="x", pady=(12, 0))
        ttk.Label(
            footer,
            text="EXACT INTEGER OPERATIONS ONLY",
            style="Eyebrow.TLabel",
        ).pack(side="left")
        ttk.Label(
            footer,
            text="A calculated result is not a proof of a mathematical conjecture.",
            style="Muted.TLabel",
            wraplength=600,
        ).pack(side="right")
    def _show_details(self, text: str) -> None:
        self.details.configure(state="normal")
        self.details.delete("1.0", "end")
        self.details.insert("1.0", text)
        self.details.configure(state="disabled")

    def calculate(self) -> None:
        try:
            record = evaluate_k3_operation(
                self.left_value.get(), self.right_value.get(), self.operation.get()
            )
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Invalid K3 operation", str(exc), parent=self)
            self.status_text.set(f"Input rejected · {exc}")
            return
        self.result_text.set(summary)
        self._show_details(details)
        self._refresh_group_map(groups, trailing_zero_groups)
        self.status_text.set("Calculation complete · exact result")
        self.notebook.select(self.calculator_page)


if __name__ == "__main__":
    KaskadWorkbench().mainloop()
