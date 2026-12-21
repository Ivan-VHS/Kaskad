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
        """Apply the shared technical shell without flattening product semantics."""
        palette = {
            "page": "#090B0E",
            "surface": "#11151B",
            "raised": "#171D25",
            "active": "#222B36",
            "ink": "#090B0E",
            "text": "#F4F6F8",
            "secondary": "#D6DCE2",
            "muted": "#9BA6B2",
            "border": "#2A3440",
            "accent": "#FFE45C",
            "hover": "#F1CE35",
            "warning": "#F0BE64",
            "selection": "#2A3440",
        }
        self._palette = palette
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
