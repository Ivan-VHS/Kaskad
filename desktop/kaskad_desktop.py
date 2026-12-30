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
            padding=(16, 11),
            focusthickness=2,
            focuscolor=palette["accent"],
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
            padding=(12, 10),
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
            rowheight=38,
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

        header = ttk.Frame(page)
        header.pack(fill="x")
        brand = ttk.Frame(header)
        brand.pack(side="left")
        ttk.Label(brand, text="KASKAD", font=("Segoe UI Semibold", 22)).pack(anchor="w")
        ttk.Label(
            brand, text="K3 POSITIONAL RESEARCH  /  EXACT FINITE OPERATIONS",
            font=("Segoe UI", 9),
        ).pack(anchor="w", pady=(1, 0))
        ttk.Label(
            header, text="B = 1000  ·  LOCAL WORKBENCH",
            font=("Segoe UI Semibold", 9), foreground=PALETTE["accent"],
        ).pack(side="right", anchor="center")

        stat_row = ttk.Frame(page)
        stat_row.pack(fill="x", pady=(16, 12))
        self._metric(stat_row, "RADIX", "1000", 0)
        self._metric(stat_row, "GROUPS", "0–999", 1)
        self._metric(stat_row, "ARITHMETIC", "EXACT", 2)
        self._metric(stat_row, "HISTORY", "SESSION", 3)

        self.notebook = ttk.Notebook(page)
        self.notebook.pack(fill="both", expand=True)

        self.calculator_page = ttk.Frame(self.notebook, padding=14)
        self.notation_page = ttk.Frame(self.notebook, padding=14)
        self.history_page = ttk.Frame(self.notebook, padding=14)
        self.notebook.add(self.calculator_page, text="K3 Calculator")
        self.notebook.add(self.notation_page, text="Notation & structure")
        self.notebook.add(self.history_page, text="Session history")

        self._build_calculator()
        self._build_notation()
        self._build_history()

        footer = ttk.Frame(page)
        footer.pack(fill="x", pady=(10, 0))
        ttk.Label(
            footer,
            text="Exact finite arithmetic only · a calculation is not a proof of a general claim.",
            wraplength=760,
        ).pack(side="left")
        ttk.Label(footer, textvariable=self.status_text, foreground=PALETTE["muted"]).pack(side="right")

    def _metric(self, parent: ttk.Frame, label: str, value: str, column: int) -> None:
        card = tk.Frame(
            parent, background=PALETTE["raised"], highlightthickness=1,
            highlightbackground=PALETTE["border"],
        )
        card.grid(row=0, column=column, sticky="ew", padx=(0 if column == 0 else 8, 0))
        parent.columnconfigure(column, weight=1)
        tk.Label(
            card, text=label, background=PALETTE["raised"],
            foreground=PALETTE["muted"], font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w", padx=12, pady=(8, 1))
        tk.Label(
            card, text=value, background=PALETTE["raised"],
            foreground=PALETTE["text"], font=("Segoe UI Semibold", 14),
        ).pack(anchor="w", padx=12, pady=(0, 9))

    def _build_calculator(self) -> None:
        columns = ttk.Panedwindow(self.calculator_page, orient="horizontal")
        columns.pack(fill="both", expand=True)
        left = ttk.Frame(columns, padding=(0, 0, 12, 0))
        right = ttk.Frame(columns, padding=(12, 0, 0, 0))
        columns.add(left, weight=3)
        columns.add(right, weight=4)

        operands = ttk.LabelFrame(left, text="Operands", padding=14)
        operands.pack(fill="x")
        ttk.Label(operands, text="Left K3 value").grid(row=0, column=0, sticky="w")
        self.left_entry = ttk.Entry(operands, textvariable=self.left_value)
        self.left_entry.grid(row=1, column=0, sticky="ew", padx=(0, 10), pady=(4, 10))
        ttk.Label(operands, text="Right K3 value").grid(row=0, column=1, sticky="w")
        self.right_entry = ttk.Entry(operands, textvariable=self.right_value)
        self.right_entry.grid(row=1, column=1, sticky="ew", pady=(4, 10))
        operands.columnconfigure(0, weight=1)
        operands.columnconfigure(1, weight=1)

        controls = ttk.Frame(operands)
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

    def _build_history(self) -> None:
        body = ttk.Frame(self.history_page)
        body.pack(fill="both", expand=True)
        header = ttk.Frame(body)
        header.pack(fill="x", pady=(0, 8))
        ttk.Label(header, text="Recent calculations", font=("Segoe UI Semibold", 13)).pack(side="left")
        ttk.Label(header, text="Session only · not saved to the research ledger").pack(side="left", padx=10)
        ttk.Button(header, text="Clear history", command=self.clear_history).pack(side="right")
        columns = ttk.Panedwindow(body, orient="vertical")
        columns.pack(fill="both", expand=True)
        table_frame = ttk.Frame(columns)
        detail_frame = ttk.Frame(columns)
        columns.add(table_frame, weight=3)
        columns.add(detail_frame, weight=2)
        self.history_tree = ttk.Treeview(
            table_frame, columns=("operation", "result"),
            show="tree headings", selectmode="browse",
        )
        self.history_tree.heading("#0", text="Calculation")
        self.history_tree.heading("operation", text="Operation")
        self.history_tree.heading("result", text="Result")
        self.history_tree.column("#0", width=350, stretch=True)
        self.history_tree.column("operation", width=110, stretch=False)
        self.history_tree.column("result", width=220, stretch=True)
        self.history_tree.pack(fill="both", expand=True)
        self.history_tree.bind("<<TreeviewSelect>>", self._open_history_item)
        ttk.Label(detail_frame, text="Selected calculation", foreground=PALETTE["accent"]).pack(anchor="w")
        self.history_details = ScrolledText(
            detail_frame, height=8, wrap="word", font=("Cascadia Mono", 9), state="disabled",
        )
        self.history_details.pack(fill="both", expand=True, pady=(5, 0))
        self.history_details.configure(
            background=PALETTE["page"], foreground=PALETTE["text"],
            insertbackground=PALETTE["accent"], selectbackground="#CCA000",
            selectforeground=PALETTE["ink"], relief="flat",
            highlightthickness=1, highlightbackground=PALETTE["border"],
            highlightcolor=PALETTE["accent"],
        )

    def _write_text(self, widget: tk.Text, value: str) -> None:
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", value)
        widget.configure(state="disabled")

    def _show_details(self, value: str) -> None:
        self._write_text(self.details, value)

    def _add_history(self, record: dict[str, object]) -> None:
        self._history_counter += 1
        item_id = str(self._history_counter)
        self.history.append(record)
        self.history_records[item_id] = record
        self.history_tree.insert(
            "", 0,
            iid=item_id,
            text=f"{record['left']}  ·  {record['right']}",
            values=(record["operation"], record["result_word"]),
        )
        children = self.history_tree.get_children()
        for item in children[MAX_HISTORY_ITEMS:]:
            self.history_tree.delete(item)
            self.history_records.pop(item, None)
        self.history = list(self.history_records.values())

    def _open_history_item(self, _event: object = None) -> None:
        selection = self.history_tree.selection()
        if not selection:
            return
        record = self.history_records.get(selection[0])
        if record is None:
            return
        self._write_text(self.history_details, str(record["details"]))

    def run_example(self, left: str, right: str, operation: str) -> None:
        self.left_value.set(left)
        self.right_value.set(right)
        self.operation.set(operation)
        self.calculate()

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
    raise SystemExit(main())
