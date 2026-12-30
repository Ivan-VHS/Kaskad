"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

from pathlib import Path
import sys

_SOURCE_ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(_SOURCE_ROOT / "src"))
sys.path.insert(0, str(_SOURCE_ROOT / "design-system"))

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
        """Apply the shared technical shell without flattening product semantics."""
        palette = {
            "page": "#080808",
            "surface": "#141414",
            "raised": "#202020",
            "active": "#2B2200",
            "ink": "#080808",
            "text": "#FFFFFF",
            "secondary": "#E5E5E5",
            "muted": "#A6A6A6",
            "border": "#3A3A3A",
            "accent": "#FFD700",
            "hover": "#FFE45C",
            "warning": "#FFD700",
            "selection": "#2B2200",
        }
        self._palette = palette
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
        style.configure("Page.TFrame", background=palette["page"])
        style.configure("Surface.TFrame", background=palette["surface"])
        style.configure("Raised.TFrame", background=palette["raised"])
        style.configure(
            "Hero.TLabel",
            background=palette["page"],
            foreground=palette["text"],
            font=("Segoe UI Semibold", 24),
        )
        style.configure(
            "Eyebrow.TLabel",
            background=palette["page"],
            foreground=palette["accent"],
            font=("Segoe UI", 9, "bold"),
        )
        style.configure(
            "Section.TLabel",
            background=palette["surface"],
            foreground=palette["secondary"],
            font=("Segoe UI Semibold", 10),
        )
        style.configure(
            "Muted.TLabel",
            background=palette["surface"],
            foreground=palette["muted"],
        )
        style.configure(
            "TButton",
            background=palette["raised"],
            foreground=palette["text"],
            bordercolor=palette["border"],
            padding=(14, 9),
            focusthickness=2,
            focuscolor=palette["accent"],
        )
        style.map(
            "TButton",
            background=[
                ("disabled", palette["active"]),
                ("pressed", palette["hover"]),
                ("active", palette["active"]),
            ],
            foreground=[
                ("disabled", palette["muted"]),
                ("active", palette["text"]),
            ],
        )
        style.configure(
            "Accent.TButton",
            background=palette["accent"],
            foreground=palette["ink"],
            bordercolor=palette["accent"],
            font=("Segoe UI Semibold", 10),
            padding=(16, 10),
        )
        style.map(
            "Accent.TButton",
            background=[("pressed", palette["hover"]), ("active", palette["hover"])],
            foreground=[("disabled", palette["muted"])],
        )
        style.configure(
            "TEntry",
            fieldbackground=palette["raised"],
            foreground=palette["text"],
            insertcolor=palette["accent"],
            bordercolor=palette["border"],
            padding=(10, 8),
        )
        style.configure(
            "TCombobox",
            fieldbackground=palette["raised"],
            background=palette["raised"],
            foreground=palette["text"],
            arrowcolor=palette["accent"],
            padding=(8, 7),
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", palette["raised"])],
            foreground=[("readonly", palette["text"])],
        )
        style.configure(
            "Treeview",
            background=palette["surface"],
            fieldbackground=palette["surface"],
            foreground=palette["text"],
            bordercolor=palette["border"],
            rowheight=34,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading",
            background=palette["raised"],
            foreground=palette["secondary"],
            relief="flat",
            font=("Segoe UI Semibold", 9),
            padding=(8, 8),
        )
        style.map(
            "Treeview",
            background=[("selected", palette["selection"])],
            foreground=[("selected", palette["accent"])],
        )
        style.configure("TNotebook", background=palette["page"], bordercolor=palette["border"])
        style.configure(
            "TNotebook.Tab",
            background=palette["raised"],
            foreground=palette["secondary"],
            padding=(14, 9),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", palette["active"])],
            foreground=[("selected", palette["accent"])],
        )
        apply_concept_tk(self, style, "chronos")

        style.configure("TSpinbox", fieldbackground=palette["raised"], foreground=palette["text"], arrowcolor=palette["accent"], bordercolor=palette["border"], padding=(8, 7))
        style.map("TSpinbox", fieldbackground=[("readonly", palette["raised"]), ("focus", palette["raised"])], bordercolor=[("focus", palette["accent"])])
        style.configure("TCheckbutton", background=palette["surface"], foreground=palette["text"], padding=(4, 6))
        style.map("TCheckbutton", foreground=[("disabled", palette["muted"]), ("active", palette["accent"])], background=[("active", palette["surface"])])
        style.configure("TRadiobutton", background=palette["surface"], foreground=palette["text"], padding=(4, 6))
        style.map("TRadiobutton", foreground=[("disabled", palette["muted"]), ("active", palette["accent"])], background=[("active", palette["surface"])])
        style.configure("TScale", background=palette["surface"], troughcolor=palette["raised"])
        style.configure("Horizontal.TProgressbar", background=palette["accent"], troughcolor=palette["raised"], bordercolor=palette["border"], lightcolor=palette["accent"], darkcolor=palette["accent"])
        style.configure("TScrollbar", background=palette["raised"], troughcolor=palette["surface"], bordercolor=palette["surface"], arrowcolor=palette["muted"])
        style.map("TScrollbar", background=[("active", palette["accent"])])
        style.configure("TSeparator", background=palette["border"])

    def _build(self) -> None:
        palette = self._palette
        page = tk.Frame(self, background=palette["page"], padx=24, pady=22)
        page.pack(fill="both", expand=True)

        header = tk.Frame(page, background=palette["page"])
        header.pack(fill="x", pady=(0, 18))
        mark = tk.Frame(header, background=palette["accent"], width=5, height=44)
        mark.pack(side="left", fill="y", padx=(0, 12))
        mark.pack_propagate(False)
        title_stack = tk.Frame(header, background=palette["page"])
        title_stack.pack(side="left")
        ttk.Label(title_stack, text="KASKAD", style="Hero.TLabel").pack(anchor="w")
        ttk.Label(
            title_stack,
            text="K3 RESEARCH  /  EXACT FINITE ARITHMETIC",
            style="Eyebrow.TLabel",
        ).pack(anchor="w", pady=(2, 0))
        ttk.Label(
            header,
            text="CANONICAL INTEGER OPERATIONS",
            style="Eyebrow.TLabel",
        ).pack(side="right", anchor="center")

        workspace = tk.Frame(page, background=palette["page"])
        workspace.pack(fill="both", expand=True)
        workspace.grid_columnconfigure(0, weight=2, minsize=300)
        workspace.grid_columnconfigure(1, weight=3, minsize=360)
        workspace.grid_rowconfigure(0, weight=1)

        inputs = tk.Frame(
            workspace,
            background=palette["surface"],
            highlightthickness=1,
            highlightbackground=palette["border"],
            padx=18,
            pady=16,
        )
        inputs.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        ttk.Label(inputs, text="CALCULATION INPUT", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            inputs,
            text="Enter canonical K3 integer words. Each operand is limited to 120 characters.",
            style="Muted.TLabel",
            wraplength=340,
        ).pack(anchor="w", pady=(6, 16))

        ttk.Label(inputs, text="LEFT OPERAND", style="Eyebrow.TLabel").pack(anchor="w")
        left_entry = ttk.Entry(inputs, textvariable=self.left_value)
        left_entry.pack(fill="x", pady=(5, 14))
        ttk.Label(inputs, text="RIGHT OPERAND", style="Eyebrow.TLabel").pack(anchor="w")
        right_entry = ttk.Entry(inputs, textvariable=self.right_value)
        right_entry.pack(fill="x", pady=(5, 14))

        ttk.Label(inputs, text="OPERATION", style="Eyebrow.TLabel").pack(anchor="w")
        choices = ttk.Combobox(
            inputs,
            textvariable=self.operation,
            state="readonly",
            values=("add", "subtract", "multiply", "compare"),
        )
        choices.pack(fill="x", pady=(5, 16))
        ttk.Button(
            inputs,
            text="Calculate exactly",
            command=self.calculate,
            style="Accent.TButton",
        ).pack(fill="x")
        ttk.Separator(inputs).pack(fill="x", pady=18)
        ttk.Label(inputs, text="RESEARCH NOTE", style="Section.TLabel").pack(anchor="w")
        ttk.Label(
            inputs,
            text="Exact arithmetic and software tests validate this implementation path; they do not prove mathematical conjectures.",
            style="Muted.TLabel",
            wraplength=340,
        ).pack(anchor="w", pady=(6, 0))

        result = tk.Frame(
            workspace,
            background=palette["surface"],
            highlightthickness=1,
            highlightbackground=palette["border"],
            padx=18,
            pady=16,
        )
        result.grid(row=0, column=1, sticky="nsew")
        result_header = tk.Frame(result, background=palette["surface"])
        result_header.pack(fill="x", pady=(0, 12))
        ttk.Label(result_header, text="RESULT INSPECTOR", style="Section.TLabel").pack(side="left")
        ttk.Label(
            result_header,
            text="Exact result · representation metadata",
            style="Muted.TLabel",
        ).pack(side="right")
        ttk.Label(
            result,
            textvariable=self.result_text,
            font=("Cascadia Mono", 13),
            wraplength=760,
        ).pack(anchor="w", fill="x", pady=(2, 10))
        self.details = tk.Text(
            result,
            height=14,
            wrap="word",
            font=("Cascadia Mono", 10),
            state="disabled",
            padx=12,
            pady=12,
            relief="flat",
            borderwidth=0,
            highlightthickness=1,
            highlightbackground=palette["border"],
            highlightcolor=palette["accent"],
        )
        self.details.pack(fill="both", expand=True)
        self.details.configure(
            background="#0B0E12",
            foreground=palette["text"],
            insertbackground=palette["accent"],
            selectbackground="#61572B",
            selectforeground="#FFFFFF",
        )

        footer = tk.Frame(page, background=palette["page"])
        footer.pack(fill="x", pady=(12, 0))
        ttk.Label(
            footer,
            text="KASKAD  ·  FINITE K3 MODEL  ·  NO CONJECTURE-PROOF CLAIM",
            style="Eyebrow.TLabel",
        ).pack(side="left")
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


from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3, subtract, to_groups, valuation_1000,
)


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, object]:
    """Evaluate one bounded operation and return deterministic display metadata."""
    if not isinstance(left, str) or not isinstance(right, str) or not left.strip() or not right.strip():
        raise ValueError("both K3 operands are required")
    if len(left) > 120 or len(right) > 120:
        raise ValueError("K3 operands are limited to 120 characters")
    left_value = parse_k3(left)
    right_value = parse_k3(right)
    if operation == "add":
        result_word = add(left, right)
    elif operation == "subtract":
        result_word = subtract(left, right)
    elif operation == "multiply":
        result_word = multiply(left, right)
    elif operation == "compare":
        comparison = compare(left, right)
        result_word = "<" if comparison < 0 else ">" if comparison > 0 else "="
    else:
        raise ValueError(f"Unsupported operation: {operation}")
    left_groups = tuple(to_groups(left_value))
    right_groups = tuple(to_groups(right_value))
    result_value = parse_k3(result_word) if operation != "compare" else None
    result_groups = tuple(to_groups(result_value)) if result_value is not None else ()
    trailing_zero_groups = valuation_1000(result_value) if result_value is not None else 0
    summary = (
        f"compare: {left} {result_word} {right}"
        if operation == "compare"
        else f"{operation}: {result_word}"
    )
    round_trip = (
        format_k3(parse_k3(result_word)) == result_word
        if result_value is not None
        else None
    )
    details = "\n".join((
        f"Operation:       {operation}",
        f"Left groups:     {list(left_groups)}",
        f"Right groups:    {list(right_groups)}",
        f"Result groups:   {list(result_groups) if result_groups else 'comparison only'}",
        f"Result depth:    {k3_depth(result_value) if result_value is not None else 'not applicable'}",
        f"Trailing groups: {trailing_zero_groups}",
        f"Round-trip:     {'PASS' if round_trip else 'not applicable'}",
    ))
    return {
        "result_word": result_word,
        "summary": summary,
        "details": details,
        "groups": result_groups,
        "trailing_zero_groups": trailing_zero_groups,
    }




if __name__ == "__main__":
    KaskadWorkbench().mainloop()
