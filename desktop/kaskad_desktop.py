"""Kaskad desktop workbench for exact finite K3 operations."""
from __future__ import annotations

import ctypes
import os
import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SOURCE_ROOT / "src"))

from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3,
    subtract, to_groups, valuation_1000,
)


def _fit_window_16_9(window: tk.Tk) -> None:
    """Center a 16:9 workspace inside the monitor work area, not behind the taskbar."""
    window.update_idletasks()
    left = top = 0
    screen_width = max(640, int(window.winfo_screenwidth()))
    screen_height = max(480, int(window.winfo_screenheight()))
    work_width, work_height = screen_width, screen_height

    if os.name == "nt":
        class _Rect(ctypes.Structure):
            _fields_ = [
                ("left", ctypes.c_long), ("top", ctypes.c_long),
                ("right", ctypes.c_long), ("bottom", ctypes.c_long),
            ]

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
        self._build()

    def _apply_ivhs_theme(self) -> None:
        """Apply the product palette through raised plates and recessed work surfaces."""
        palette = {
            "page": "#050505", "surface": "#141414", "raised": "#1F1F1F",
            "active": "#2E2E2E", "ink": "#0A0A0A", "text": "#FFFFFF",
            "secondary": "#F5EED6", "muted": "#D4D4D4", "border": "#4A4A4A",
            "accent": "#FFE600", "hover": "#E09F00", "warning": "#FFC400",
            "selection": "#2E2E2E",
        }
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", 10))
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
        choices = ttk.Combobox(
            controls, textvariable=self.operation, state="readonly", width=16,
            values=("add", "subtract", "multiply", "compare"),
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
            page,
            text="Exact integer operations only. A passing calculation or software test is not a proof of a mathematical conjecture.",
            wraplength=900,
        ).pack(anchor="w", pady=(12, 0))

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


if __name__ == "__main__":
    KaskadWorkbench().mainloop()
