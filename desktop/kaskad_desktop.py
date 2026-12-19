"""Kaskad desktop workbench for exact finite K3 operations."""
from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SOURCE_ROOT / "src"))

from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3,
    subtract, to_groups, valuation_1000,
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
    def __init__(self) -> None:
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
        self._build()

    def _apply_ivhs_theme(self) -> None:
        palettes = {
            "dark": {
                "page": "#080808", "surface": "#151515", "raised": "#222222",
                "active": "#303030", "ink": "#111111", "text": "#F7F4EA",
                "secondary": "#E7DFC9", "muted": "#B8B4A8", "border": "#45423B",
                "accent": "#E7BE45", "hover": "#C99D2F", "warning": "#DCA64B",
                "selection": "#3A3322",
            },
            "paper": {
                "page": "#F2EEE4", "surface": "#FBF8F0", "raised": "#E8E1D4",
                "active": "#DCD2C1", "ink": "#171612", "text": "#171612",
                "secondary": "#4C473D", "muted": "#686257", "border": "#C8BFAF",
                "accent": "#B88918", "hover": "#9A7113", "warning": "#9C5B16",
                "selection": "#E9DDBD",
            },
        }
        palette = palettes.get(self._theme_mode, palettes["dark"])
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", self._font_size))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", background=palette["surface"], foreground=palette["text"])
        style.configure("TFrame", background=palette["surface"])
        style.configure("TLabel", background=palette["surface"], foreground=palette["text"])
        style.configure("TRadiobutton", background=palette["surface"], foreground=palette["text"])
        style.map("TRadiobutton", background=[("active", palette["active"])], foreground=[("active", palette["accent"])])
        style.configure("TSpinbox", fieldbackground=palette["raised"], foreground=palette["text"], arrowcolor=palette["accent"])
        style.configure("Muted.TLabel", background=palette["surface"], foreground=palette["muted"])
        style.configure("Accent.TLabel", background=palette["surface"], foreground=palette["accent"], font=("Segoe UI Semibold", 11))
        style.configure("TLabelFrame", background=palette["surface"], foreground=palette["accent"], bordercolor=palette["border"])
        style.configure("TLabelFrame.Label", background=palette["surface"], foreground=palette["accent"])
        style.configure("TButton", background=palette["raised"], foreground=palette["text"], bordercolor=palette["border"], padding=(12, 8))
        style.map("TButton", background=[("disabled", palette["active"]), ("pressed", palette["hover"]), ("active", palette["active"])], foreground=[("disabled", palette["muted"]), ("active", palette["accent"])])
        style.configure("Accent.TButton", background=palette["accent"], foreground=palette["ink"], bordercolor=palette["accent"], font=("Segoe UI Semibold", 10))
        style.map("Accent.TButton", background=[("pressed", palette["hover"]), ("active", palette["hover"])], foreground=[("disabled", palette["muted"])])
        style.configure("TEntry", fieldbackground=palette["raised"], foreground=palette["text"], insertcolor=palette["accent"], bordercolor=palette["border"])
        style.configure("TCombobox", fieldbackground=palette["raised"], background=palette["raised"], foreground=palette["text"], arrowcolor=palette["accent"])
        style.map("TCombobox", fieldbackground=[("readonly", palette["raised"])], foreground=[("readonly", palette["text"])])
        style.configure("Treeview", background=palette["surface"], fieldbackground=palette["surface"], foreground=palette["text"], bordercolor=palette["border"], rowheight=28)
        style.configure("Treeview.Heading", background=palette["raised"], foreground=palette["secondary"], relief="flat")
        style.map("Treeview", background=[("selected", palette["selection"])], foreground=[("selected", palette["accent"])])
        style.configure("TNotebook", background=palette["page"], bordercolor=palette["border"])
        style.configure("TNotebook.Tab", background=palette["raised"], foreground=palette["secondary"], padding=(12, 7))
        style.map("TNotebook.Tab", background=[("selected", palette["active"])], foreground=[("selected", palette["accent"])])
        self._palette = palette
        if hasattr(self, "details"):
            self.details.configure(
                background=palette["page"], foreground=palette["text"],
                insertbackground=palette["accent"], selectbackground=palette["selection"],
                selectforeground=palette["text"], highlightbackground=palette["border"],
                highlightcolor=palette["accent"], font=("Cascadia Mono", self._font_size),
            )

    def apply_preferences(self) -> None:
        theme = self.theme_choice.get()
        try:
            font_size = int(self.font_size_choice.get())
        except (tk.TclError, ValueError):
            messagebox.showerror("Invalid font size", "Choose a whole-number font size from 9 to 16.", parent=self)
            return
        if theme not in {"dark", "paper"} or not 9 <= font_size <= 16:
            messagebox.showerror("Invalid preferences", "Choose a theme and a font size from 9 to 16.", parent=self)
            return
        self._theme_mode = theme
        self._font_size = font_size
        self._ui_preferences = {"version": _UI_PREFERENCES_VERSION, "theme": theme, "font_size": font_size}
        self._apply_ivhs_theme()
        saved = _save_ui_preferences(self._ui_preferences)
        if not saved:
            messagebox.showwarning(
                "Preferences are temporary",
                "The settings are active for this session, but could not be saved to disk.",
                parent=self,
            )
        self.status_text.set("Preferences saved locally" if saved else "Preferences active for this session")

    def copy_result(self) -> None:
        text = self.result_text.get().strip()
        details = self.details.get("1.0", "end-1c").strip() if hasattr(self, "details") else ""
        if not text and not details:
            return
        self.clipboard_clear()
        self.clipboard_append(text + ("\n\n" + details if details else ""))
        self.status_text.set("Result copied to clipboard")

    def _refresh_group_map(self, groups: object, trailing_zero_groups: int) -> None:
        for item in self.group_tree.get_children():
            self.group_tree.delete(item)
        try:
            values = list(groups)  # type: ignore[arg-type]
        except TypeError:
            values = [groups]
        self.group_summary.set(
            f"{len(values)} base-1000 group(s) · {trailing_zero_groups} trailing zero group(s) · least-significant first"
        )
        for index, group in enumerate(values):
            self.group_tree.insert(
                "", "end",
                values=(index, str(group), f"1000^{index}"),
            )

    def _build(self) -> None:
        menu_bar = tk.Menu(self)
        file_menu = tk.Menu(menu_bar, tearoff=False)
        file_menu.add_command(label="Copy result", command=self.copy_result, accelerator="Ctrl+C")
        file_menu.add_command(label="Clear operands", command=self.clear_operands)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.destroy)
        menu_bar.add_cascade(label="File", menu=file_menu)
        view_menu = tk.Menu(menu_bar, tearoff=False)
        view_menu.add_command(label="Calculator", command=lambda: self.notebook.select(self.calculator_page))
        view_menu.add_command(label="Base-1000 groups", command=lambda: self.notebook.select(self.groups_page))
        view_menu.add_command(label="Settings", command=lambda: self.notebook.select(self.settings_page))
        menu_bar.add_cascade(label="Navigate", menu=view_menu)
        self.configure(menu=menu_bar)

        page = ttk.Frame(self, padding=18)
        page.pack(fill="both", expand=True)
        header = ttk.Frame(page)
        header.pack(fill="x", pady=(0, 12))
        ttk.Label(header, text="KASKAD", font=("Segoe UI Semibold", 22)).pack(anchor="w")
        ttk.Label(header, text="K3 · EXACT FINITE ARITHMETIC", font=("Segoe UI", 9)).pack(anchor="w", pady=(3, 0))
        self.notebook = ttk.Notebook(page)
        self.notebook.pack(fill="both", expand=True)
        self.calculator_page = ttk.Frame(self.notebook, padding=16)
        self.groups_page = ttk.Frame(self.notebook, padding=16)
        self.settings_page = ttk.Frame(self.notebook, padding=16)
        self.notebook.add(self.calculator_page, text="Calculator")
        self.notebook.add(self.groups_page, text="Group map")
        self.notebook.add(self.settings_page, text="Settings")
        self.notebook.enable_traversal()

        form = ttk.LabelFrame(self.calculator_page, text="Operands", padding=14)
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
            controls, textvariable=self.operation, state="readonly", width=16,
            values=("add", "subtract", "multiply", "compare"),
        )
        choices.pack(side="left", padx=10)
        ttk.Button(controls, text="Calculate exactly", command=self.calculate, style="Accent.TButton").pack(side="left")
        output = ttk.LabelFrame(self.calculator_page, text="Result", padding=16)
        output.pack(fill="both", expand=True, pady=(14, 0))
        ttk.Label(output, textvariable=self.result_text, font=("Cascadia Mono", 12), wraplength=880).pack(anchor="w")
        self.details = tk.Text(output, height=12, wrap="word", font=("Cascadia Mono", self._font_size), state="disabled")
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(relief="flat", highlightthickness=1)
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
        left_word = self.left_value.get().strip()
        right_word = self.right_value.get().strip()
        if len(left_word) > 120 or len(right_word) > 120:
            messagebox.showerror("Input limit", "Each operand is limited to 120 characters in the desktop workbench.")
            return
        try:
            left = parse_k3(left_word)
            right = parse_k3(right_word)
            operation = self.operation.get()
            if operation == "add":
                result = add(left_word, right_word)
                summary = f"{left_word} + {right_word} = {result}"
                value = parse_k3(result)
            elif operation == "subtract":
                result = subtract(left_word, right_word)
                summary = f"{left_word} - {right_word} = {result}"
                value = parse_k3(result)
            elif operation == "multiply":
                result = multiply(left_word, right_word)
                summary = f"{left_word} × {right_word} = {result}"
                value = parse_k3(result)
            else:
                relation = compare(left_word, right_word)
                symbol = "<" if relation < 0 else ">" if relation > 0 else "="
                summary = f"{left_word} {symbol} {right_word}"
                value = left
                result = summary
            groups = to_groups(value)
            trailing_zero_groups = valuation_1000(value)
            if operation == "compare":
                details = (
                    f"Left integer:  {left}\n"
                    f"Right integer: {right}\n"
                    f"Comparison: {result}\n"
                )
            else:
                details = (
                    f"Left integer:  {left}\n"
                    f"Right integer: {right}\n"
                    f"Result word:   {result}\n"
                    f"Result integer:{value}\n"
                    f"Canonical groups (least-significant first): {groups}\n"
                    f"Representation depth: {k3_depth(value)}\n"
                    f"Trailing zero groups: {trailing_zero_groups}\n"
                    f"Round-trip: {parse_k3(format_k3(value)) == value}"
                )
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Invalid K3 operation", str(exc))
            return
        self.result_text.set(summary)
        self._show_details(details)
        self._refresh_group_map(groups, trailing_zero_groups)
        self.status_text.set("Calculation complete · exact result")
        self.notebook.select(self.calculator_page)


if __name__ == "__main__":
    KaskadWorkbench().mainloop()
