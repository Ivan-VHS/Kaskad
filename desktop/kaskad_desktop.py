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
        """Apply the product palette through raised plates and recessed work surfaces."""
        palette = {
            "page": "#050505", "surface": "#141414", "raised": "#1F1F1F",
            "active": "#2E2E2E", "ink": "#0A0A0A", "text": "#FFFFFF",
            "secondary": "#F5EED6", "muted": "#D4D4D4", "border": "#4A4A4A",
            "accent": "#FFE600", "hover": "#E09F00", "warning": "#FFC400",
            "selection": "#2E2E2E",
        }
        palette = palettes.get(self._theme_mode, palettes["dark"])
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", self._font_size))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        edge_light = "#646464"
        edge_shadow = "#080808"
        style.configure(".", background=palette["page"], foreground=palette["text"])
        style.configure("TFrame", background=palette["page"])
        style.configure("Page.TFrame", background=palette["page"])
        style.configure(
            "Workbench.TFrame", background=palette["surface"], borderwidth=2,
            bordercolor=palette["border"], lightcolor=edge_light,
            darkcolor=edge_shadow, relief="sunken",
        )
        style.configure(
            "Pane.TFrame", background=palette["surface"], borderwidth=1,
            bordercolor=palette["border"], lightcolor=edge_light,
            darkcolor=edge_shadow, relief="raised",
        )
        style.configure(
            "Toolbar.TFrame", background=palette["raised"], borderwidth=1,
            bordercolor=palette["border"], lightcolor=edge_light,
            darkcolor=edge_shadow, relief="raised",
        )
        style.configure(
            "Status.TFrame", background=palette["active"], borderwidth=1,
            bordercolor=palette["border"], lightcolor=edge_light,
            darkcolor=edge_shadow, relief="sunken",
        )
        style.configure("TLabel", background=palette["page"], foreground=palette["text"])
        style.configure(
            "Title.TLabel", background=palette["raised"], foreground=palette["text"],
            font=("Segoe UI Semibold", 19), padding=(10, 7),
        )
        style.configure(
            "Meta.TLabel", background=palette["raised"], foreground=palette["secondary"],
            font=("Cascadia Mono", 9), padding=(6, 7),
        )
        style.configure(
            "Muted.TLabel", background=palette["page"], foreground=palette["muted"],
            font=("Segoe UI", 9),
        )
        style.configure(
            "TLabelframe", background=palette["surface"], foreground=palette["text"],
            bordercolor=palette["border"], lightcolor=edge_light,
            darkcolor=edge_shadow, borderwidth=1, relief="raised", padding=10,
        )
        style.configure(
            "TLabelframe.Label", background=palette["surface"],
            foreground=palette["accent"], font=("Segoe UI Semibold", 9),
        )
        style.configure(
            "TButton", background=palette["raised"], foreground=palette["text"],
            bordercolor=palette["border"], lightcolor=edge_light, darkcolor=edge_shadow,
            borderwidth=1, relief="raised", padding=(14, 11), focusthickness=2,
        )
        style.map(
            "TButton",
            background=[("disabled", palette["active"]), ("pressed", palette["active"]), ("active", palette["raised"])],
            foreground=[("disabled", palette["muted"]), ("active", palette["accent"])],
            relief=[("pressed", "sunken"), ("!pressed", "raised")],
        )
        style.configure(
            "Accent.TButton", background=palette["accent"], foreground=palette["ink"],
            bordercolor=palette["accent"], lightcolor="#FFF3A0", darkcolor="#8D7600",
            borderwidth=1, relief="raised", padding=(16, 11),
            font=("Segoe UI Semibold", 10),
        )
        style.map(
            "Accent.TButton",
            background=[("disabled", palette["active"]), ("pressed", palette["hover"]), ("active", palette["hover"])],
            foreground=[("disabled", palette["muted"]), ("!disabled", palette["ink"])],
            relief=[("pressed", "sunken"), ("!pressed", "raised")],
        )
        style.configure(
            "TEntry", fieldbackground=palette["page"], foreground=palette["text"],
            insertcolor=palette["accent"], bordercolor=palette["border"],
            lightcolor=edge_shadow, darkcolor=edge_light, relief="sunken",
            borderwidth=2, padding=(9, 7),
        )
        style.map("TEntry", bordercolor=[("focus", palette["accent"])])
        style.configure(
            "TCombobox", fieldbackground=palette["page"], background=palette["raised"],
            foreground=palette["text"], arrowcolor=palette["accent"],
            bordercolor=palette["border"], lightcolor=edge_shadow,
            darkcolor=edge_light, relief="sunken", padding=(8, 6),
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", palette["page"])],
            foreground=[("readonly", palette["text"])],
            bordercolor=[("focus", palette["accent"])],
        )
        style.configure(
            "Treeview", background=palette["surface"], fieldbackground=palette["surface"],
            foreground=palette["text"], bordercolor=palette["border"],
            rowheight=36, relief="sunken", borderwidth=1,
        )
        style.configure(
            "Treeview.Heading", background=palette["raised"],
            foreground=palette["secondary"], relief="raised",
            borderwidth=1, padding=(9, 8),
        )
        style.map(
            "Treeview",
            background=[("selected", palette["selection"])],
            foreground=[("selected", palette["accent"])],
        )
        style.configure(
            "TNotebook", background=palette["page"], bordercolor=palette["border"],
            borderwidth=1, tabmargins=(2, 3, 2, 0),
        )
        style.configure(
            "TNotebook.Tab", background=palette["raised"],
            foreground=palette["secondary"], padding=(14, 9),
            borderwidth=1, relief="raised",
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", palette["active"]), ("active", palette["surface"])],
            foreground=[("selected", palette["accent"]), ("active", palette["text"])],
            relief=[("selected", "sunken"), ("!selected", "raised")],
        )
        style.configure("TSeparator", background=palette["border"])
        style.configure(
            "Horizontal.TProgressbar", background=palette["accent"],
            troughcolor=palette["active"], bordercolor=palette["border"],
            lightcolor=palette["accent"], darkcolor=palette["hover"],
        )
    def _build(self) -> None:
        page = ttk.Frame(self, padding=22, style="Workbench.TFrame")
        page.pack(fill="both", expand=True)
        ttk.Label(page, text="KASKAD", style="Title.TLabel").pack(anchor="w")
        ttk.Label(page, text="K3 · EXACT FINITE ARITHMETIC", style="Meta.TLabel").pack(anchor="w", pady=(0, 18))
        form = ttk.LabelFrame(page, text="Operands", padding=14)
        form.pack(fill="x")
        ttk.Label(form, text="Left K3 value").grid(row=0, column=0, sticky="w")
        ttk.Entry(form, textvariable=self.left_value, width=42).grid(row=1, column=0, sticky="ew", padx=(0, 14), pady=(4, 10))
        ttk.Label(form, text="Right K3 value").grid(row=0, column=1, sticky="w")
        ttk.Entry(form, textvariable=self.right_value, width=42).grid(row=1, column=1, sticky="ew", pady=(4, 10))
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)
        controls = ttk.Frame(form, style="Toolbar.TFrame", padding=6)
        controls.grid(row=2, column=0, columnspan=2, sticky="ew")
        ttk.Label(controls, text="Operation").pack(side="left")
        self.operation_choice = ttk.Combobox(
            controls, textvariable=self.operation, state="readonly", width=16,
            values=("add", "subtract", "multiply", "compare"), takefocus=True,
        )
        choices.pack(side="left", padx=10)
        ttk.Button(controls, text="Calculate exactly", command=self.calculate, style="Accent.TButton").pack(side="left")
        output = ttk.LabelFrame(page, text="Result", padding=16)
        output.pack(fill="both", expand=True, pady=(16, 0))
        ttk.Label(output, textvariable=self.result_text, font=("Cascadia Mono", 12), wraplength=880, style="Meta.TLabel").pack(anchor="w")
        self.details = tk.Text(output, height=12, wrap="word", font=("Cascadia Mono", 10), state="disabled")
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(background="#0A0A0A", foreground="#FFFFFF", insertbackground="#FFE600", selectbackground="#CCA000", selectforeground="#0A0A0A", relief="sunken", borderwidth=2, highlightthickness=1, highlightbackground="#4A4A4A", highlightcolor="#F7FF00")
        ttk.Label(
            self.calculator_page,
            text="Exact integer operations only. A passing calculation or software test is not a proof of a mathematical conjecture.",
            wraplength=900,
        ).pack(anchor="w", pady=(10, 0))

        ttk.Label(self.groups_page, text="BASE-1000 REPRESENTATION", font=("Segoe UI Semibold", 14)).pack(anchor="w")
        ttk.Label(
            self.groups_page,
            text="The result is displayed using the actual canonical groups returned by Kaskad. Positions are listed least-significant first; the weight column names the base-1000 position.",
            wraplength=880,
        ).pack(anchor="w", pady=(5, 12))
        self.group_summary = tk.StringVar(value="Run a calculation to inspect its canonical group structure.")
        ttk.Label(self.groups_page, textvariable=self.group_summary, style="Muted.TLabel").pack(anchor="w", pady=(0, 8))
        self.group_tree = ttk.Treeview(self.groups_page, columns=("position", "group", "weight"), show="headings", height=12)
        for column, heading, width, anchor in (
            ("position", "Position", 110, "center"),
            ("group", "Canonical group", 420, "w"),
            ("weight", "Place value", 180, "center"),
        ):
            self.group_tree.heading(column, text=heading)
            self.group_tree.column(column, width=width, anchor=anchor, stretch=column == "group")
        self.group_tree.pack(fill="both", expand=True)

        ttk.Label(self.settings_page, text="WORKSPACE PREFERENCES", font=("Segoe UI Semibold", 14)).pack(anchor="w")
        ttk.Label(
            self.settings_page,
            text="Choose a matte graphite or warm paper surface. This changes presentation only; exact K3 arithmetic and its input contract remain unchanged.",
            wraplength=880,
        ).pack(anchor="w", pady=(5, 14))
        self.theme_choice = tk.StringVar(value=self._theme_mode)
        ttk.Radiobutton(self.settings_page, text="Graphite · matte dark", variable=self.theme_choice, value="dark").pack(anchor="w", pady=3)
        ttk.Radiobutton(self.settings_page, text="Paper · warm light", variable=self.theme_choice, value="paper").pack(anchor="w", pady=3)
        font_row = ttk.Frame(self.settings_page)
        font_row.pack(fill="x", pady=(12, 10))
        ttk.Label(font_row, text="Monospace result size (9–16)").pack(side="left")
        self.font_size_choice = tk.IntVar(value=self._font_size)
        ttk.Spinbox(font_row, from_=9, to=16, textvariable=self.font_size_choice, width=6).pack(side="right")
        ttk.Button(self.settings_page, text="Apply and save preferences", command=self.apply_preferences, style="Accent.TButton").pack(anchor="w", pady=(8, 0))
        ttk.Label(self.settings_page, text="Preferences are stored locally in your user configuration directory.", style="Muted.TLabel").pack(anchor="w", pady=(12, 0))

        self.status_text = tk.StringVar(value="Ready · exact finite arithmetic")
        ttk.Label(page, textvariable=self.status_text, style="Muted.TLabel", anchor="w").pack(fill="x", pady=(9, 0))
        self._apply_ivhs_theme()

    def clear_operands(self) -> None:
        self.left_value.set("")
        self.right_value.set("")
        self.result_text.set("Enter two canonical K3 integers and calculate.")
        self._show_details("")
        self._refresh_group_map([], 0)
        self.status_text.set("Operands cleared")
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
