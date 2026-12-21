"""Kaskad desktop workbench for exact finite K3 operations.

The interface exposes only operations provided by the canonical kaskad_k3
package. Session history is intentionally volatile; research claims and proof
records remain in the repository's canonical data store.
"""
from __future__ import annotations

import ctypes
import os
import sys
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


PALETTE = {
    "page": "#050505",
    "surface": "#141414",
    "raised": "#1F1F1F",
    "active": "#2E2E2E",
    "ink": "#0A0A0A",
    "text": "#FFFFFF",
    "secondary": "#F5EED6",
    "muted": "#D4D4D4",
    "border": "#4A4A4A",
    "accent": "#FFE600",
    "hover": "#E09F00",
    "warning": "#FFC400",
    "selection": "#2E2E2E",
}

MAX_OPERAND_LENGTH = 120
MAX_HISTORY_ITEMS = 100


def evaluate_k3_operation(left_word: str, right_word: str, operation: str) -> dict[str, object]:
    """Evaluate one bounded operation using the canonical K3 implementation."""
    left_text = left_word.strip()
    right_text = right_word.strip()
    if not left_text or not right_text:
        raise ValueError("Enter both K3 operands.")
    if len(left_text) > MAX_OPERAND_LENGTH or len(right_text) > MAX_OPERAND_LENGTH:
        raise ValueError(
            f"Each operand is limited to {MAX_OPERAND_LENGTH} characters."
        )

    left = parse_k3(left_text)
    right = parse_k3(right_text)

    if operation == "add":
        result_word = add(left_text, right_text)
        summary = f"{left_text} + {right_text} = {result_word}"
        result_value = parse_k3(result_word)
    elif operation == "subtract":
        result_word = subtract(left_text, right_text)
        summary = f"{left_text} - {right_text} = {result_word}"
        result_value = parse_k3(result_word)
    elif operation == "multiply":
        result_word = multiply(left_text, right_text)
        summary = f"{left_text} × {right_text} = {result_word}"
        result_value = parse_k3(result_word)
    elif operation == "compare":
        relation = compare(left_text, right_text)
        symbol = "<" if relation < 0 else ">" if relation > 0 else "="
        result_word = symbol
        summary = f"{left_text} {symbol} {right_text}"
        result_value = None
    else:
        raise ValueError(f"Unsupported operation: {operation}")

    left_groups = to_groups(left)
    right_groups = to_groups(right)
    lines = [
        f"Left operand:   {left_text}",
        f"Left integer:   {left}",
        f"Left groups:    {left_groups}  (least-significant first)",
        f"Left depth:     {k3_depth(left)}",
        f"Left zero tail: {valuation_1000(left)}",
        "",
        f"Right operand:  {right_text}",
        f"Right integer:  {right}",
        f"Right groups:   {right_groups}  (least-significant first)",
        f"Right depth:    {k3_depth(right)}",
        f"Right zero tail:{valuation_1000(right)}",
        "",
        f"Operation:      {operation}",
        f"Result:         {summary}",
    ]
    if result_value is not None:
        canonical = format_k3(result_value)
        round_trip = parse_k3(canonical) == result_value
        lines.extend(
            [
                f"Result integer: {result_value}",
                f"Result groups:  {to_groups(result_value)}",
                f"Result depth:   {k3_depth(result_value)}",
                f"Zero tail:      {valuation_1000(result_value)}",
                f"Round-trip:     {'PASS' if round_trip else 'FAIL'}",
            ]
        )
        if not round_trip:
            raise ArithmeticError("The canonical K3 formatting round-trip failed.")
    else:
        lines.append("Comparison:     exact finite integer ordering")

    return {
        "left": left_text,
        "right": right_text,
        "operation": operation,
        "summary": summary,
        "details": "\n".join(lines),
        "result_word": result_word,
    }


class KaskadWorkbench(tk.Tk):
    """Exact K3 calculator and read-only session inspector."""

    def __init__(self) -> None:
        _set_windows_dpi_awareness()
        super().__init__()
        self.title("Kaskad · K3 Research Workbench")
        self.geometry("1180x820")
        self.minsize(880, 620)
        self.configure(background=PALETTE["page"])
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
        self.option_add("*Font", ("Segoe UI", 10))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", background=PALETTE["surface"], foreground=PALETTE["text"])
        style.configure("TFrame", background=PALETTE["surface"])
        style.configure("TLabel", background=PALETTE["surface"], foreground=PALETTE["text"])
        style.configure(
            "TLabelFrame", background=PALETTE["surface"],
            foreground=PALETTE["accent"], bordercolor=PALETTE["border"],
        )
        style.configure(
            "TLabelFrame.Label", background=PALETTE["surface"],
            foreground=PALETTE["accent"],
        )
        style.configure(
            "TButton", background=PALETTE["raised"], foreground=PALETTE["text"],
            bordercolor=PALETTE["border"], padding=(12, 8),
        )
        style.map(
            "TButton",
            background=[
                ("disabled", PALETTE["active"]),
                ("pressed", PALETTE["hover"]),
                ("active", PALETTE["active"]),
            ],
            foreground=[("disabled", PALETTE["muted"]), ("active", PALETTE["accent"])],
        )
        style.configure(
            "Accent.TButton", background=PALETTE["accent"], foreground=PALETTE["ink"],
            bordercolor=PALETTE["accent"], font=("Segoe UI Semibold", 10),
            padding=(14, 9),
        )
        style.map(
            "Accent.TButton",
            background=[("pressed", PALETTE["hover"]), ("active", PALETTE["hover"])],
        )
        style.configure(
            "TEntry", fieldbackground=PALETTE["raised"], foreground=PALETTE["text"],
            insertcolor=PALETTE["accent"], bordercolor=PALETTE["border"], padding=7,
        )
        style.configure(
            "TCombobox", fieldbackground=PALETTE["raised"],
            background=PALETTE["raised"], foreground=PALETTE["text"],
            arrowcolor=PALETTE["accent"], padding=6,
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", PALETTE["raised"])],
            foreground=[("readonly", PALETTE["text"])],
        )
        style.configure(
            "Treeview", background=PALETTE["surface"],
            fieldbackground=PALETTE["surface"], foreground=PALETTE["text"],
            bordercolor=PALETTE["border"], rowheight=30,
        )
        style.configure(
            "Treeview.Heading", background=PALETTE["raised"],
            foreground=PALETTE["secondary"], relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", PALETTE["selection"])],
            foreground=[("selected", PALETTE["accent"])],
        )
        style.configure(
            "TNotebook", background=PALETTE["page"],
            bordercolor=PALETTE["border"],
        )
        style.configure(
            "TNotebook.Tab", background=PALETTE["raised"],
            foreground=PALETTE["secondary"], padding=(14, 9),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", PALETTE["active"])],
            foreground=[("selected", PALETTE["accent"])],
        )

    def _build_menu(self) -> None:
        menu = tk.Menu(self, tearoff=False)
        file_menu = tk.Menu(menu, tearoff=False)
        file_menu.add_command(label="Calculate exactly", command=self.calculate, accelerator="Ctrl+Enter")
        file_menu.add_command(label="Copy result", command=self.copy_result, accelerator="Ctrl+Shift+C")
        file_menu.add_separator()
        file_menu.add_command(label="Clear inputs", command=self.clear_inputs, accelerator="Ctrl+L")
        file_menu.add_command(label="Clear session history", command=self.clear_history)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.destroy)
        menu.add_cascade(label="File", menu=file_menu)

        view_menu = tk.Menu(menu, tearoff=False)
        view_menu.add_command(label="Calculator", command=lambda: self.notebook.select(self.calculator_page))
        view_menu.add_command(label="Notation and structure", command=lambda: self.notebook.select(self.notation_page))
        view_menu.add_command(label="Session history", command=lambda: self.notebook.select(self.history_page))
        menu.add_cascade(label="View", menu=view_menu)

        help_menu = tk.Menu(menu, tearoff=False)
        help_menu.add_command(
            label="About Kaskad",
            command=lambda: messagebox.showinfo(
                "Kaskad Workbench",
                "Exact finite operations over the canonical K3 positional representation. "
                "Session history is temporary and is not a research ledger or a proof record.",
                parent=self,
            ),
        )
        menu.add_cascade(label="Help", menu=help_menu)
        self.configure(menu=menu)

    def _build(self) -> None:
        page = ttk.Frame(self, padding=18)
        page.pack(fill="both", expand=True)
        ttk.Label(page, text="KASKAD", font=("Segoe UI Semibold", 22)).pack(anchor="w")
        ttk.Label(page, text="K3 · EXACT FINITE ARITHMETIC", font=("Segoe UI", 9)).pack(anchor="w", pady=(0, 10))
        self.visual = tk.Canvas(
            page, height=84, background="#101010", highlightthickness=1,
            highlightbackground="#4A4A4A", borderwidth=0,
        )
        self.visual.pack(fill="x", pady=(0, 16))
        self.visual.bind("<Configure>", self._draw_k3_lattice)
        self.after_idle(self._draw_k3_lattice)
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
        self.operation_choice = ttk.Combobox(
            controls, textvariable=self.operation, state="readonly", width=16,
            values=("add", "subtract", "multiply", "compare"), takefocus=True,
        )
        choices.pack(side="left", padx=10)
        ttk.Button(
            controls, text="Calculate exactly", command=self.calculate,
            style="Accent.TButton",
        ).pack(side="right")
        self.left_entry.bind("<Return>", self._calculate_shortcut)
        self.right_entry.bind("<Return>", self._calculate_shortcut)

        examples = ttk.LabelFrame(left, text="Verified operation examples", padding=12)
        examples.pack(fill="x", pady=(12, 0))
        for label, left_value, right_value, operation in (
            ("Carry · 1k + 1", "1k", "1", "add"),
            ("Boundary · 1k1 − 999", "1k1", "999", "subtract"),
            ("Scale · 2k × 3", "2k", "3", "multiply"),
            ("Order · 1k1 vs 999", "1k1", "999", "compare"),
        ):
            ttk.Button(
                examples, text=label,
                command=lambda a=left_value, b=right_value, op=operation: self.run_example(a, b, op),
            ).pack(fill="x", pady=2)

        result_card = ttk.LabelFrame(right, text="Exact result", padding=12)
        result_card.pack(fill="both", expand=True)
        self.result_label = ttk.Label(
            result_card, textvariable=self.result_text,
            font=("Cascadia Mono", 12, "bold"), wraplength=620,
        )
        self.result_label.pack(anchor="w", fill="x")
        actions = ttk.Frame(result_card)
        actions.pack(fill="x", pady=(10, 8))
        ttk.Button(actions, text="Copy result", command=self.copy_result).pack(side="left")
        ttk.Button(actions, text="Clear inputs", command=self.clear_inputs).pack(side="left", padx=8)
        self.details = ScrolledText(
            result_card, height=15, wrap="word",
            font=("Cascadia Mono", 9), state="disabled",
        )
        self.details.pack(fill="both", expand=True)
        self.details.configure(
            background=PALETTE["page"], foreground=PALETTE["text"],
            insertbackground=PALETTE["accent"], selectbackground="#CCA000",
            selectforeground=PALETTE["ink"], relief="flat",
            highlightthickness=1, highlightbackground=PALETTE["border"],
            highlightcolor=PALETTE["accent"],
        )
        self._show_details(
            "Input is parsed by the canonical K3 package.\n"
            "Results show exact integer values, positional groups and formatting checks."
        )

    def _build_notation(self) -> None:
        content = ttk.Frame(self.notation_page)
        content.pack(fill="both", expand=True)
        ttk.Label(
            content, text="K3 POSITIONAL NOTATION",
            font=("Segoe UI Semibold", 14), foreground=PALETTE["accent"],
        ).pack(anchor="w", pady=(2, 12))
        facts = (
            ("Radix", "B = 1000 = 10³"),
            ("Canonical coefficient", "Each positional group is an integer from 0 through 999."),
            ("Group separator", "The letter k separates positional groups; it is not a multiplication sign."),
            ("Value", "A finite K3 integer is the exact sum of each group times its corresponding power of 1000."),
            ("Zero preservation", "Zero groups required by canonical positional representation are preserved."),
            ("Computation boundary", "This workbench handles finite exact operations. A finite calculation does not prove a general theorem."),
        )
        for label, description in facts:
            section = ttk.LabelFrame(content, text=label, padding=12)
            section.pack(fill="x", pady=5)
            ttk.Label(section, text=description, wraplength=940, justify="left").pack(anchor="w")
        ttk.Label(
            content,
            text="For canonical definitions, claims, proof obligations and research records, use the Kaskad source documents. This view is a notation reference, not a proof ledger.",
            wraplength=950, foreground=PALETTE["muted"],
        ).pack(anchor="w", pady=(12, 0))

    def _draw_k3_lattice(self, _event: object | None = None) -> None:
        canvas = self.visual
        canvas.delete("all")
        width = max(canvas.winfo_width(), 520)
        height = max(canvas.winfo_height(), 70)
        center_x = width * 0.72
        center_y = height * 0.60
        points = []
        for row in range(4):
            for column in range(row + 1):
                x = center_x + (column - row / 2) * 34
                y = center_y - row * 16
                points.append((x, y))
        for index, (x, y) in enumerate(points):
            for other_x, other_y in points[index + 1:]:
                if abs(other_y - y) <= 17 and abs(other_x - x) <= 35:
                    canvas.create_line(x, y, other_x, other_y, fill="#454545", width=1)
        for index, (x, y) in enumerate(points):
            radius = 4 if index == 0 else 3
            canvas.create_oval(x - radius, y - radius, x + radius, y + radius,
                               fill="#FFE600" if index == 0 else "#777777", outline="")
        canvas.create_text(18, 18, anchor="w", fill="#FFE600",
                           font=("Segoe UI", 8, "bold"), text="K3 / POSITIONAL STRUCTURE")
        canvas.create_text(18, 43, anchor="w", fill="#D4D4D4",
                           font=("Cascadia Mono", 8), text="EXACT INTEGER SPACE  ·  CANONICAL GROUPS")
        canvas.create_line(18, height - 10, width - 18, height - 10, fill="#343434")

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

        self.last_result = record
        self.result_text.set(str(record["summary"]))
        self._show_details(str(record["details"]))
        self._add_history(record)
        self.status_text.set(
            f"Calculated exactly · {len(self.history)} session records · no conjecture proof implied"
        )

    def copy_result(self) -> None:
        if self.last_result is None:
            self.status_text.set("No result to copy.")
            return
        self.clipboard_clear()
        self.clipboard_append(str(self.last_result["summary"]))
        self.status_text.set("Result copied to clipboard.")

    def clear_inputs(self) -> None:
        self.left_value.set("")
        self.right_value.set("")
        self.left_entry.focus_set()
        self.status_text.set("Operands cleared.")

    def clear_history(self) -> None:
        self.history.clear()
        self.history_records.clear()
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        self._write_text(self.history_details, "Session history cleared.")
        self.status_text.set("Session history cleared · no research records were changed.")

    def _calculate_shortcut(self, _event: tk.Event | None = None) -> str:
        self.calculate()
        return "break"

    def _clear_inputs_shortcut(self, _event: tk.Event | None = None) -> str:
        self.clear_inputs()
        return "break"

    def _copy_shortcut(self, _event: tk.Event | None = None) -> str:
        self.copy_result()
        return "break"

    def _clear_selection_shortcut(self, _event: tk.Event | None = None) -> str:
        try:
            self.focus_set()
        except tk.TclError:
            pass
        return "break"


if __name__ == "__main__":
    KaskadWorkbench().mainloop()
