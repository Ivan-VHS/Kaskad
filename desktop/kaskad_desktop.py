"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

import sys
from pathlib import Path

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
_SOURCE_PACKAGE = str(_SOURCE_ROOT / "src")
if _SOURCE_PACKAGE not in sys.path:
    sys.path.insert(0, _SOURCE_PACKAGE)

from triad_theme import THEME_LABELS, THEME_OPTIONS, apply_theme, load_theme  # noqa: E402

from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3,
    subtract, to_groups, valuation_1000,
)


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, str]:
    """Keep the legacy desktop result shape over the canonical K3 engine."""
    if not isinstance(left, str) or not isinstance(right, str):
        raise TypeError("both K3 operands must be text")
    if not left.strip() or not right.strip():
        raise ValueError("both K3 operands are required")
    if operation not in {"add", "subtract", "multiply", "compare"}:
        raise ValueError(f"Unsupported operation: {operation!r}")

    record: K3WorkbenchResult = _evaluate_k3_operation(left, right, operation)
    if operation == "compare":
        result_word = {-1: "<", 0: "=", 1: ">"}[record.comparison]
    else:
        result_word = record.result_text

        rect = _Rect()
        try:
            get_work_area = ctypes.windll.user32.SystemParametersInfoW
            if get_work_area(0x0030, 0, ctypes.byref(rect), 0):
                left, top = int(rect.left), int(rect.top)
                work_width = max(640, int(rect.right - rect.left))
                work_height = max(480, int(rect.bottom - rect.top))
        except (AttributeError, OSError, TypeError):
            pass

    max_width = min(int(work_width * 0.94), 2560)
    max_height = min(int(work_height * 0.92), 1440)
    # Choose whole 16:9 units so the initial geometry has no rounding drift.
    units = max(40, min(max_width // 16, max_height // 9))
    width, height = 16 * units, 9 * units
    x = left + max(0, (work_width - width) // 2)
    y = top + max(0, (work_height - height) // 2)
    window.geometry(f"{width}x{height}+{x}+{y}")


def _set_windows_dpi_awareness() -> None:
    """Use per-monitor-v2 DPI awareness before Tk creates native windows."""
    if os.name != "nt":
        return
    try:
        setter = getattr(ctypes.windll.user32, "SetProcessDpiAwarenessContext", None)
        if setter is not None and setter(ctypes.c_void_p(-4)):
            return
        shcore = getattr(ctypes, "windll", None)
        if shcore is not None:
            try:
                shcore.shcore.SetProcessDpiAwareness(2)
                return
            except (AttributeError, OSError):
                pass
        ctypes.windll.user32.SetProcessDPIAware()
    except (AttributeError, OSError):
        return


class KaskadWorkbench(tk.Tk):
    def __init__(self) -> None:
        _set_windows_dpi_awareness()
        super().__init__()
        self.title("Kaskad · K3 Research Workbench")
        self.minsize(760, 520)
        _fit_window_16_9(self)
        self._apply_ivhs_theme()
        self.left_value = tk.StringVar(value="1k1")
        self.right_value = tk.StringVar(value="999")
        self.operation = tk.StringVar(value="add")
        self.result_text = tk.StringVar(value="Enter two canonical K3 integers and calculate.")
        self._theme_mode = load_theme("Kaskad", "triad-3-pine-saffron")
        self._build()
        self.bind("<Control-Return>", lambda _event: self.calculate())
        self.bind("<Control-l>", lambda _event: self.clear_inputs())

    def _apply_ivhs_theme(self) -> None:
        palette = {
            "page": "#0C0B09", "surface": "#181511", "raised": "#25201A",
            "active": "#403326", "ink": "#21180F", "text": "#F3EDE4",
            "secondary": "#D8C9B6", "muted": "#B3A18D", "border": "#5A4937",
            "accent": "#E8BE76", "hover": "#F1D39A", "warning": "#E8BE76",
            "selection": "#403326", "success": "#8FC6A0", "danger": "#E8897D",
            "info": "#86B9D5",
        }
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", 10))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", background=palette["surface"], foreground=palette["text"])
        style.configure("TFrame", background=palette["surface"])
        style.configure("TLabel", background=palette["surface"], foreground=palette["text"])
        style.configure("TLabelFrame", background=palette["surface"], foreground=palette["accent"], bordercolor=palette["border"])
        style.configure("TLabelFrame.Label", background=palette["surface"], foreground=palette["accent"])
        style.configure("TButton", background=palette["raised"], foreground=palette["text"], bordercolor=palette["border"], padding=(12, 12), focusthickness=2, focuscolor=palette["accent"])
        style.map("TButton", background=[("disabled", palette["active"]), ("pressed", palette["hover"]), ("active", palette["active"])], foreground=[("disabled", palette["muted"]), ("active", palette["accent"])])
        style.configure("Accent.TButton", background=palette["accent"], foreground=palette["ink"], bordercolor=palette["accent"], font=("Segoe UI Semibold", 10))
        style.map("Accent.TButton", background=[("pressed", palette["hover"]), ("active", palette["hover"])], foreground=[("disabled", palette["muted"])])
        style.configure("TEntry", fieldbackground=palette["raised"], foreground=palette["text"], insertcolor=palette["accent"], bordercolor=palette["border"], padding=(8, 10), focusthickness=2, focuscolor=palette["accent"])
        style.configure("TCombobox", fieldbackground=palette["raised"], background=palette["raised"], foreground=palette["text"], arrowcolor=palette["accent"], padding=(8, 10), focusthickness=2, focuscolor=palette["accent"])
        style.map("TCombobox", fieldbackground=[("readonly", palette["raised"])], foreground=[("readonly", palette["text"])])
        style.configure("Treeview", background=palette["surface"], fieldbackground=palette["surface"], foreground=palette["text"], bordercolor=palette["border"], rowheight=28)
        style.configure("Treeview.Heading", background=palette["raised"], foreground=palette["secondary"], relief="flat")
        style.map("Treeview", background=[("selected", palette["selection"])], foreground=[("selected", palette["accent"])])
        style.configure("TNotebook", background=palette["page"], bordercolor=palette["border"])
        style.configure("TNotebook.Tab", background=palette["raised"], foreground=palette["secondary"], padding=(12, 7))
        style.map("TNotebook.Tab", background=[("selected", palette["active"])], foreground=[("selected", palette["accent"])])

    def _build(self) -> None:
        page = ttk.Frame(self, padding=22)
        page.pack(fill="both", expand=True)
        header = ttk.Frame(page)
        header.pack(fill="x")
        ttk.Label(header, text="KASKAD", font=("Segoe UI Semibold", 22)).pack(side="left")
        self.theme_choice = ttk.Combobox(header, state="readonly", width=28, values=THEME_LABELS)
        selected_label = next((label for label, key in THEME_OPTIONS.items()
                               if key == self._theme_mode), THEME_LABELS[2])
        self.theme_choice.set(selected_label)
        self.theme_choice.pack(side="right")
        self.theme_choice.bind("<<ComboboxSelected>>", self._select_theme)
        ttk.Label(page, text="K3 · EXACT FINITE ARITHMETIC", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 18))
        form = ttk.LabelFrame(page, text="Operands", padding=14)
        form.pack(fill="x")
        ttk.Label(form, text="Left K3 value").grid(row=0, column=0, sticky="w")
        self.left_entry = ttk.Entry(form, textvariable=self.left_value, width=42, takefocus=True)
        self.left_entry.grid(row=1, column=0, sticky="ew", padx=(0, 14), pady=(4, 10))
        ttk.Label(form, text="Right K3 value").grid(row=0, column=1, sticky="w")
        self.right_entry = ttk.Entry(form, textvariable=self.right_value, width=42, takefocus=True)
        self.right_entry.grid(row=1, column=1, sticky="ew", pady=(4, 10))
        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)
        controls = ttk.Frame(form)
        controls.grid(row=2, column=0, columnspan=2, sticky="ew")
        ttk.Label(controls, text="Operation").pack(side="left")
        self.operation_choice = ttk.Combobox(
            controls, textvariable=self.operation, state="readonly", width=16,
            values=("add", "subtract", "multiply", "compare"), takefocus=True,
        )
        choices.pack(side="left", padx=10)
        ttk.Button(controls, text="Calculate exactly  ↵", command=self.calculate, style="Accent.TButton").pack(side="left")
        ttk.Button(controls, text="Copy output", command=self.copy_result).pack(side="left", padx=(8, 0))
        output = ttk.LabelFrame(page, text="Result", padding=16)
        output.pack(fill="both", expand=True, pady=(16, 0))
        ttk.Label(output, textvariable=self.result_text, font=("Cascadia Mono", 12), wraplength=880).pack(anchor="w")
        self.details = tk.Text(output, height=12, wrap="word", font=("Cascadia Mono", 10), state="disabled")
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(background="#0C0B09", foreground="#F3EDE4", insertbackground="#E8BE76", selectbackground="#403326", selectforeground="#F3EDE4", relief="flat", highlightthickness=1, highlightbackground="#5A4937", highlightcolor="#E8BE76")
        ttk.Label(
            page,
            text="Exact integer operations only. A passing calculation or software test is not a proof of a mathematical conjecture.",
            wraplength=900,
        ).pack(anchor="w", pady=(12, 0))

        self.bind_all("<F5>", lambda event: self._run_shortcut(event, self.calculate), add="+")
        self.bind_all("<Control-Return>", lambda event: self._run_shortcut(event, self.calculate), add="+")
        self.bind_all("<Control-l>", lambda event: self._run_shortcut(event, self._focus_left), add="+")
        self.bind_all("<Control-Shift-L>", lambda event: self._run_shortcut(event, self._focus_right), add="+")
        self.left_entry.focus_set()

    def _run_shortcut(self, event: tk.Event, action: object) -> str | None:
        """Dispatch shortcuts only for this workbench, not another Tk dialog."""
        try:
            if event.widget.winfo_toplevel() is not self:
                return None
        except tk.TclError:
            return None
        if callable(action):
            action()
        return "break"

    def _focus_left(self) -> None:
        self.left_entry.focus_set()
        self.left_entry.selection_range(0, "end")

    def _focus_right(self) -> None:
        self.right_entry.focus_set()
        self.right_entry.selection_range(0, "end")

    def _show_details(self, text: str) -> None:
        self.details.configure(state="normal")
        self.details.delete("1.0", "end")
        self.details.insert("1.0", text)
        self.details.configure(state="disabled")

    def copy_result(self) -> None:
        """Copy the current summary and full exact-result detail."""
        detail = self.details.get("1.0", "end-1c").strip()
        summary = self.result_text.get().strip()
        payload = summary if not detail else f"{summary}\n\n{detail}"
        if not payload:
            return
        self.clipboard_clear()
        self.clipboard_append(payload)
        self.update_idletasks()

    def clear_inputs(self) -> None:
        """Reset operands and clear the previous result without changing data."""
        self.left_value.set("")
        self.right_value.set("")
        self.result_text.set("Enter two canonical K3 integers and calculate.")
        self._show_details("")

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


if __name__ == "__main__":
    raise SystemExit(main())
