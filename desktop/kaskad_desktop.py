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
    """Open a centered 16:9 work area while respecting the current display."""
    window.update_idletasks()
    screen_width = max(640, int(window.winfo_screenwidth()))
    screen_height = max(480, int(window.winfo_screenheight()))
    height_limit = min(int(screen_height * 0.82), 1440)
    width = min(int(screen_width * 0.82), 2560, int(height_limit * 16 / 9))
    width = max(640, width)
    height = max(360, min(height_limit, int(width * 9 / 16)))
    width = int(height * 16 / 9)
    x = max(0, (screen_width - width) // 2)
    y = max(0, (screen_height - height) // 2)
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
        self.option_add("*Font", ("Segoe UI", 10))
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
        style.configure("TNotebook.Tab", background=palette["raised"], foreground=palette["secondary"], padding=(13, 8))
        style.map("TNotebook.Tab", background=[("selected", palette["selection"])], foreground=[("selected", palette["jade_light"])])
    def _build(self) -> None:
        palette = self._ui_palette
        page = ttk.Frame(self, padding=22)
        page.pack(fill="both", expand=True)

        heading = ttk.Frame(page)
        heading.pack(fill="x", pady=(0, 16))
        title_block = ttk.Frame(heading)
        title_block.pack(side="left", fill="x", expand=True)
        ttk.Label(title_block, text="KASKAD", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            title_block,
            text="K3  /  EXACT FINITE ARITHMETIC  /  RESEARCH WORKBENCH",
            style="Eyebrow.TLabel",
        ).pack(anchor="w", pady=(3, 0))
        ttk.Label(heading, text="JADE ATLAS  ·  LOCAL CALCULATION", style="Muted.TLabel").pack(side="right", anchor="center")

        operands = ttk.LabelFrame(page, text="EXACT OPERATION", padding=16)
        operands.pack(fill="x")
        ttk.Label(operands, text="Left operand · K3").grid(row=0, column=0, sticky="w", padx=(0, 12))
        ttk.Label(operands, text="Right operand · K3").grid(row=0, column=1, sticky="w")
        left_entry = ttk.Entry(operands, textvariable=self.left_value, width=42)
        right_entry = ttk.Entry(operands, textvariable=self.right_value, width=42)
        left_entry.grid(row=1, column=0, sticky="ew", padx=(0, 12), pady=(5, 12))
        right_entry.grid(row=1, column=1, sticky="ew", pady=(5, 12))
        operands.columnconfigure(0, weight=1)
        operands.columnconfigure(1, weight=1)

        controls = ttk.Frame(operands)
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
