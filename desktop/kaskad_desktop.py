"""Kaskad desktop workbench for exact finite K3 operations."""
from __future__ import annotations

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


class KaskadWorkbench(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Kaskad · K3 Research Workbench")
        self.geometry("980x680")
        self.minsize(760, 520)
        self._apply_ivhs_theme()
        self.left_value = tk.StringVar(value="1k1")
        self.right_value = tk.StringVar(value="999")
        self.operation = tk.StringVar(value="add")
        self.result_text = tk.StringVar(value="Enter two canonical K3 integers and calculate.")
        self._build()

    def _apply_ivhs_theme(self) -> None:
        palette = {
            "page": "#050505",
            "surface": "#141414",
            "raised": "#1F1F1F",
            "active": "#2E2E2E",
            "ink": "#0A0A0A",
            "text": "#FFFFFF",
            "secondary": "#F5EED6",
            "muted": "#D4D4D4",
            "dim": "#A6A6A6",
            "border": "#4A4A4A",
            "accent": "#FFE600",
            "hover": "#E09F00",
            "warning": "#FFC400",
            "selection": "#2E2E2E",
        }
        self.configure(background=palette["page"])
        self.option_add("*Font", ("Segoe UI", 10))
        self.option_add("*TCombobox*Listbox.font", ("Segoe UI", 10))

        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            ".", background=palette["page"], foreground=palette["text"],
            font=("Segoe UI", 10),
        )
        style.configure("TFrame", background=palette["page"])
        style.configure("Surface.TFrame", background=palette["surface"])
        style.configure(
            "TLabel", background=palette["page"], foreground=palette["text"],
            padding=(0, 1),
        )
        style.configure(
            "Title.TLabel", background=palette["page"], foreground=palette["text"],
            font=("Segoe UI", 20, "bold"), padding=(0, 2),
        )
        style.configure(
            "Eyebrow.TLabel", background=palette["page"], foreground=palette["muted"],
            font=("Segoe UI", 9, "bold"),
        )
        style.configure(
            "Muted.TLabel", background=palette["page"], foreground=palette["muted"],
            font=("Segoe UI", 9),
        )
        style.configure(
            "TLabelFrame", background=palette["surface"], foreground=palette["text"],
            bordercolor=palette["border"], relief="solid", padding=12,
        )
        style.configure(
            "TLabelFrame.Label", background=palette["surface"], foreground=palette["accent"],
            font=("Segoe UI", 10, "bold"),
        )
        style.configure(
            "TButton", background=palette["raised"], foreground=palette["text"],
            bordercolor=palette["border"], lightcolor=palette["raised"],
            darkcolor=palette["border"], borderwidth=1, relief="flat",
            padding=(13, 9), focusthickness=2, focuscolor=palette["accent"],
        )
        style.map(
            "TButton",
            background=[
                ("disabled", palette["active"]), ("pressed", palette["active"]),
                ("active", palette["surface"]),
            ],
            foreground=[
                ("disabled", palette["dim"]), ("pressed", palette["accent"]),
                ("active", palette["accent"]),
            ],
        )
        style.configure(
            "Accent.TButton", background=palette["accent"], foreground=palette["ink"],
            bordercolor=palette["accent"], lightcolor=palette["accent"],
            darkcolor=palette["accent"], font=("Segoe UI", 10, "bold"),
            padding=(15, 10),
        )
        style.map(
            "Accent.TButton",
            background=[("disabled", palette["active"]), ("pressed", palette["hover"]), ("active", palette["hover"])],
            foreground=[("disabled", palette["dim"]), ("!disabled", palette["ink"])],
        )
        style.configure(
            "TEntry", fieldbackground=palette["raised"], foreground=palette["text"],
            insertcolor=palette["accent"], bordercolor=palette["border"],
            padding=(9, 8), relief="flat",
        )
        style.map(
            "TEntry",
            bordercolor=[("focus", palette["accent"])],
            fieldbackground=[("disabled", palette["surface"])],
        )
        style.configure(
            "TCombobox", fieldbackground=palette["raised"], background=palette["raised"],
            foreground=palette["text"], arrowcolor=palette["accent"],
            bordercolor=palette["border"], padding=(8, 7),
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", palette["raised"]), ("disabled", palette["surface"])],
            foreground=[("readonly", palette["text"]), ("disabled", palette["dim"])],
            selectbackground=[("readonly", palette["selection"])],
            selectforeground=[("readonly", palette["text"])],
        )
        style.configure(
            "TSpinbox", fieldbackground=palette["raised"], foreground=palette["text"],
            arrowcolor=palette["accent"], bordercolor=palette["border"], padding=(8, 7),
        )
        style.configure(
            "Treeview", background=palette["surface"], fieldbackground=palette["surface"],
            foreground=palette["text"], bordercolor=palette["border"], rowheight=34,
            font=("Segoe UI", 10),
        )
        style.configure(
            "Treeview.Heading", background=palette["raised"], foreground=palette["secondary"],
            relief="flat", font=("Segoe UI", 9, "bold"), padding=(10, 8),
        )
        style.map(
            "Treeview",
            background=[("selected", palette["selection"])],
            foreground=[("selected", palette["accent"])],
        )
        style.configure("TNotebook", background=palette["page"], borderwidth=0, tabmargins=(0, 4, 0, 0))
        style.configure(
            "TNotebook.Tab", background=palette["raised"], foreground=palette["secondary"],
            padding=(14, 9), font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", palette["active"]), ("active", palette["surface"])],
            foreground=[("selected", palette["accent"]), ("active", palette["text"])],
        )
        style.configure(
            "TCheckbutton", background=palette["page"], foreground=palette["text"],
            indicatorcolor=palette["raised"], padding=(4, 5),
        )
        style.map(
            "TCheckbutton",
            background=[("active", palette["page"])],
            foreground=[("active", palette["accent"])],
        )
        style.configure(
            "Horizontal.TProgressbar", background=palette["accent"],
            troughcolor=palette["raised"], bordercolor=palette["border"],
        )
        style.configure(
            "Vertical.TScrollbar", background=palette["raised"],
            troughcolor=palette["page"], bordercolor=palette["page"],
            arrowcolor=palette["muted"],
        )

    def _build(self) -> None:
        page = ttk.Frame(self, padding=22)
        page.pack(fill="both", expand=True)
        ttk.Label(page, text="KASKAD", style="Title.TLabel").pack(anchor="w")
        ttk.Label(page, text="K3 · EXACT FINITE ARITHMETIC", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 18))
        form = ttk.LabelFrame(page, text="Operands", padding=14)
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
        output = ttk.LabelFrame(page, text="Result", padding=16)
        output.pack(fill="both", expand=True, pady=(16, 0))
        ttk.Label(output, textvariable=self.result_text, font=("Cascadia Mono", 12), wraplength=880).pack(anchor="w")
        self.details = tk.Text(output, height=12, wrap="word", font=("Cascadia Mono", 10), state="disabled")
        self.details.pack(fill="both", expand=True, pady=(12, 0))
        self.details.configure(background="#0A0A0A", foreground="#FFFFFF", insertbackground="#FFE600", selectbackground="#CCA000", selectforeground="#0A0A0A", relief="flat", highlightthickness=1, highlightbackground="#4A4A4A", highlightcolor="#F7FF00")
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
