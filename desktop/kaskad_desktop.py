"""Kaskad Workbench: exact K3 calculator, bounded sheets, matrices and plots."""
from __future__ import annotations

import csv
import json
import os
import re
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "design-system"))

from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3, subtract,
    to_groups, valuation_1000,
)

APP_VERSION = "0.3.0"
ROWS, COLS, MAX_CELLS = 20, 12, 240
MAX_MATRIX_SIDE, MAX_FORMULA = 8, 128
COLUMNS = tuple(chr(65 + i) for i in range(COLS))
CELL = re.compile(r"^([A-L])([1-9][0-9]?)$", re.I)
ATOM = re.compile(r"^([A-L][1-9][0-9]?)(?:\s*([+*\-])\s*([A-L][1-9][0-9]?))?$", re.I)
RANGE = re.compile(r"^(SUM|PRODUCT)\(\s*([A-L][1-9][0-9]?):([A-L][1-9][0-9]?)\s*\)$", re.I)


class SheetError(ValueError):
    """A bounded worksheet formula or cell reference is invalid."""


def _cell_ref(row: int, col: int) -> str:
    return f"{COLUMNS[col]}{row + 1}"


def _position(reference: str) -> tuple[int, int]:
    match = CELL.fullmatch(reference.strip())
    if not match:
        raise SheetError(f"Invalid cell reference: {reference!r}")
    col = ord(match.group(1).upper()) - 65
    row = int(match.group(2)) - 1
    if not 0 <= row < ROWS:
        raise SheetError(f"Cell row must be between 1 and {ROWS}.")
    return row, col


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, str]:
    """Evaluate one exact, canonical K3 operation and produce a finite receipt."""
    left_word, right_word = str(left).strip(), str(right).strip()
    if not left_word or not right_word:
        raise ValueError("Enter both K3 operands.")
    if len(left_word) > 120 or len(right_word) > 120:
        raise ValueError("Each K3 operand is limited to 120 characters.")
    left_value, right_value = parse_k3(left_word), parse_k3(right_word)
    operation = str(operation).lower().strip()
    operations = {"add": (add, "+"), "subtract": (subtract, "−"), "multiply": (multiply, "×")}
    if operation == "compare":
        relation = compare(left_word, right_word)
        result = "=" if relation == 0 else ">" if relation > 0 else "<"
        summary = f"{format_k3(left_value)}  {result}  {format_k3(right_value)}"
        detail = (
            "K3 COMPARISON\n────────────────────────────────────────\n"
            f"Left:             {format_k3(left_value)}\nRight:            {format_k3(right_value)}\n"
            f"Relation:         {result}\n"
            f"Left groups:      {', '.join(map(str, to_groups(left_value)))}\n"
            f"Right groups:     {', '.join(map(str, to_groups(right_value)))}\n\n"
            "Comparison is exact over the canonical finite integer model."
        )
        return {"result_word": result, "summary": summary, "details": detail}
    if operation not in operations:
        raise ValueError(f"Unsupported operation: {operation}")
    function, symbol = operations[operation]
    result_word = function(left_word, right_word)
    number = parse_k3(result_word)
    valuation = valuation_1000(number)
    valuation_text = "infinite (zero)" if number == 0 else str(valuation)
    round_trip = format_k3(number) == result_word
    detail = (
        "K3 EXACT RESULT\n────────────────────────────────────────\n"
        f"Expression:      {format_k3(left_value)}  {symbol}  {format_k3(right_value)}\n"
        f"Result:          {result_word}\nInteger value:   {number}\n"
        f"Depth:           {k3_depth(number)} positions\n"
        f"Groups:          {', '.join(map(str, to_groups(number)))}\n"
        f"Valuation:       {valuation_text}\n"
        f"Round-trip:     {'PASS' if round_trip else 'FAIL'}\n\n"
        "Evidence boundary: this is a finite computation, not a proof of a general claim."
    )
    return {"result_word": result_word, "summary": f"{format_k3(left_value)}  {symbol}  {format_k3(right_value)}  =  {result_word}", "details": detail}


def evaluate_sheet_formula(expression: str, cells: dict[str, str]) -> str:
    """Evaluate one worksheet expression without eval(), macros or code execution."""
    raw = expression.strip()
    if not raw.startswith("="):
        return format_k3(parse_k3(raw)) if raw else ""
    source = raw[1:].strip()
    visiting: set[str] = set()

    def value(reference: str) -> int:
        key = reference.upper()
        if key in visiting:
            raise SheetError(f"Circular reference at {key}.")
        visiting.add(key)
        content = cells.get(key, "").strip()
        try:
            if not content:
                result = 0
            elif content.startswith("="):
                result = parse_k3(evaluate(content))
            else:
                result = parse_k3(content)
        finally:
            visiting.remove(key)
        return result

    def evaluate(formula: str) -> str:
        match = RANGE.fullmatch(formula)
        if match:
            start, end = _position(match.group(2)), _position(match.group(3))
            r0, c0 = start
            r1, c1 = end
            if r1 < r0 or c1 < c0:
                raise SheetError("Range end must not precede its start.")
            numbers = [value(_cell_ref(r, c)) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)]
            total = 0 if match.group(1).upper() == "SUM" else 1
            for number in numbers:
                total = total + number if match.group(1).upper() == "SUM" else total * number
            return format_k3(total)
        match = ATOM.fullmatch(formula)
        if not match:
            raise SheetError("Supported formulas: =A1, =A1+B1, =A1-B1, =A1*B1, =SUM(A1:B4), =PRODUCT(A1:B4).")
        left = value(match.group(1))
        if not match.group(2):
            return format_k3(left)
        right = value(match.group(3))
        result = {"+": left + right, "-": left - right, "*": left * right}[match.group(2)]
        return format_k3(result)

    if len(source) > MAX_FORMULA:
        raise SheetError(f"Formula is limited to {MAX_FORMULA} characters.")
    return evaluate(source)


def matrix_operation(left: list[list[int]], operation: str, right: list[list[int]] | None = None) -> list[list[int]]:
    """Perform exact bounded integer matrix operations."""
    rows, cols = len(left), len(left[0]) if left else 0
    if not rows or rows > MAX_MATRIX_SIDE or not cols or cols > MAX_MATRIX_SIDE or any(len(r) != cols for r in left):
        raise ValueError("Matrix A must be rectangular and no larger than 8 × 8.")
    if operation == "transpose":
        return [[left[r][c] for r in range(rows)] for c in range(cols)]
    if operation == "determinant":
        if rows != cols or rows > 5:
            raise ValueError("Exact determinant is available for square matrices up to 5 × 5.")
        def det(matrix: list[list[int]]) -> int:
            if len(matrix) == 1:
                return matrix[0][0]
            return sum(((-1) ** col) * matrix[0][col] * det([row[:col] + row[col + 1:] for row in matrix[1:]]) for col in range(len(matrix)))
        return [[det(left)]]
    if right is None:
        raise ValueError("Matrix B is required for this operation.")
    br, bc = len(right), len(right[0]) if right else 0
    if not br or br > MAX_MATRIX_SIDE or not bc or bc > MAX_MATRIX_SIDE or any(len(r) != bc for r in right):
        raise ValueError("Matrix B must be rectangular and no larger than 8 × 8.")
    if operation == "add":
        if (rows, cols) != (br, bc):
            raise ValueError("Matrix addition requires equal dimensions.")
        return [[left[r][c] + right[r][c] for c in range(cols)] for r in range(rows)]
    if operation == "multiply":
        if cols != br:
            raise ValueError("Matrix multiplication requires columns(A) = rows(B).")
        return [[sum(left[r][k] * right[k][c] for k in range(cols)) for c in range(bc)] for r in range(rows)]
    raise ValueError(f"Unsupported matrix operation: {operation}")


def parse_matrix(source: str) -> list[list[int]]:
    """Parse a bounded matrix from comma/space separated canonical K3 integers."""
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    if not lines or len(lines) > MAX_MATRIX_SIDE:
        raise ValueError("Enter between 1 and 8 non-empty matrix rows.")
    matrix: list[list[int]] = []
    for line in lines:
        tokens = [item for item in re.split(r"[,;\s]+", line) if item]
        if not 1 <= len(tokens) <= MAX_MATRIX_SIDE:
            raise ValueError("Each matrix row must contain between 1 and 8 values.")
        matrix.append([parse_k3(token) for token in tokens])
    if len({len(row) for row in matrix}) != 1:
        raise ValueError("All matrix rows must have equal length.")
    return matrix


class KaskadWorkbench(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"Kaskad Workbench · Ivan-VHS  |  {APP_VERSION}")
        self.geometry("1440x900")
        self.minsize(1080, 700)
        self.palette = {
            "page": "#0C0F13", "surface": "#151A20", "raised": "#1D252E",
            "text": "#F2F4F6", "muted": "#9DA8B3", "border": "#35404B",
            "accent": "#F0D45C", "selection": "#4A4327", "canvas": "#10151B",
        }
        self.configure(bg=self.palette["page"])
        self._style()
        self.cells: dict[str, str] = {}
        self.sheet_path: Path | None = None
        self._build()

    def _style(self) -> None:
        p = self.palette
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure(".", background=p["surface"], foreground=p["text"], font=("Segoe UI", 10))
        style.configure("TFrame", background=p["surface"])
        style.configure("TLabel", background=p["surface"], foreground=p["text"])
        style.configure("Muted.TLabel", foreground=p["muted"])
        style.configure("TButton", background=p["raised"], foreground=p["text"], padding=(12, 8), bordercolor=p["border"])
        style.map("TButton", background=[("active", p["selection"]), ("pressed", p["accent"])])
        style.configure("Accent.TButton", background=p["accent"], foreground="#171717", font=("Segoe UI Semibold", 10))
        style.configure("TNotebook", background=p["page"], bordercolor=p["border"])
        style.configure("TNotebook.Tab", background=p["raised"], foreground=p["text"], padding=(16, 10))
        style.map("TNotebook.Tab", background=[("selected", p["selection"])], foreground=[("selected", p["accent"])])
        style.configure("Treeview", background=p["surface"], fieldbackground=p["surface"], foreground=p["text"], rowheight=28)
        style.configure("Treeview.Heading", background=p["raised"], foreground=p["muted"], padding=7)
        style.map("Treeview", background=[("selected", p["selection"])], foreground=[("selected", p["accent"])])

    def _build(self) -> None:
        p = self.palette
        header = tk.Frame(self, bg=p["page"], padx=22, pady=16)
        header.pack(fill="x")
        tk.Label(header, text="KASKAD", bg=p["page"], fg=p["text"], font=("Segoe UI Semibold", 22)).pack(side="left")
        tk.Label(header, text="WORKBENCH  /  K3 MATHEMATICAL COMPUTING", bg=p["page"], fg=p["accent"], font=("Segoe UI", 9, "bold")).pack(side="left", padx=18, pady=9)
        self.status = tk.StringVar(value="Ready · exact finite K3 arithmetic")
        ttk.Label(header, textvariable=self.status, style="Muted.TLabel").pack(side="right", pady=10)
        body = tk.Frame(self, bg=p["page"], padx=18, pady=(0, 12))
        body.pack(fill="both", expand=True)
        body.columnconfigure(0, weight=0, minsize=176)
        body.columnconfigure(1, weight=1)
        body.columnconfigure(2, weight=0, minsize=222)
        body.rowconfigure(0, weight=1)
        rail = tk.Frame(body, bg=p["surface"], padx=12, pady=14, highlightbackground=p["border"], highlightthickness=1)
        rail.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        tk.Label(rail, text="WORKSPACE", bg=p["surface"], fg=p["accent"], font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(0, 10))
        for name, page in (("Calculator", 0), ("Worksheet", 1), ("Matrix Lab", 2), ("Plot Studio", 3), ("Research", 4)):
            ttk.Button(rail, text=name, command=lambda n=page: self.tabs.select(n)).pack(fill="x", pady=4)
        ttk.Separator(rail).pack(fill="x", pady=12)
        ttk.Button(rail, text="New worksheet", command=self.new_sheet).pack(fill="x", pady=3)
        ttk.Button(rail, text="Open worksheet…", command=self.open_sheet).pack(fill="x", pady=3)
        ttk.Button(rail, text="Save worksheet", command=self.save_sheet).pack(fill="x", pady=3)

        center = tk.Frame(body, bg=p["surface"], highlightbackground=p["border"], highlightthickness=1)
        center.grid(row=0, column=1, sticky="nsew", padx=4)
        center.rowconfigure(0, weight=1)
        center.columnconfigure(0, weight=1)
        self.tabs = ttk.Notebook(center)
        self.tabs.grid(row=0, column=0, sticky="nsew", padx=8, pady=8)
        self._build_calculator()
        self._build_sheet()
        self._build_matrix()
        self._build_plot()
        self._build_research()

        inspector = tk.Frame(body, bg=p["surface"], padx=13, pady=14, highlightbackground=p["border"], highlightthickness=1)
        inspector.grid(row=0, column=2, sticky="nsew", padx=(10, 0))
        tk.Label(inspector, text="INSPECTOR", bg=p["surface"], fg=p["accent"], font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.inspector = tk.Text(inspector, bg=p["canvas"], fg=p["text"], insertbackground=p["accent"], relief="flat", wrap="word", font=("Cascadia Mono", 9), padx=10, pady=10)
        self.inspector.pack(fill="both", expand=True, pady=(10, 0))
        self._inspect("KASKAD WORKBENCH\n\nK3 exact integer engine\nBounded worksheet formulas\nFinite matrix operations\nExact integer plot inputs\n\nComputation is evidence within its input domain; it is not a general proof.")
        footer = tk.Label(self, text="Ivan-VHS  ·  K3 RESEARCH WORKBENCH  ·  COMPUTATION ≠ PROOF", bg=p["page"], fg=p["muted"], anchor="w", padx=22, pady=8, font=("Segoe UI", 8, "bold"))
        footer.pack(fill="x")

    def _inspect(self, text: str) -> None:
        self.inspector.configure(state="normal")
        self.inspector.delete("1.0", "end")
        self.inspector.insert("1.0", text)
        self.inspector.configure(state="disabled")

    def _build_calculator(self) -> None:
        page = ttk.Frame(self.tabs, padding=18)
        self.tabs.add(page, text="K3 Calculator")
        page.columnconfigure(0, weight=1)
        page.columnconfigure(1, weight=1)
        ttk.Label(page, text="Exact K3 arithmetic", font=("Segoe UI Semibold", 18)).grid(row=0, column=0, columnspan=2, sticky="w", pady=(2, 18))
        self.left = tk.StringVar(value="1k1")
        self.right = tk.StringVar(value="999")
        self.operation = tk.StringVar(value="add")
        for row, label, variable in ((1, "LEFT OPERAND", self.left), (2, "RIGHT OPERAND", self.right)):
            ttk.Label(page, text=label, style="Muted.TLabel").grid(row=row, column=0, sticky="w", pady=6)
            ttk.Entry(page, textvariable=variable, font=("Cascadia Mono", 12)).grid(row=row, column=1, sticky="ew", pady=6)
        ttk.Label(page, text="OPERATION", style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=6)
        ttk.Combobox(page, textvariable=self.operation, state="readonly", values=("add", "subtract", "multiply", "compare")).grid(row=3, column=1, sticky="ew", pady=6)
        ttk.Button(page, text="Calculate exactly", style="Accent.TButton", command=self.calculate).grid(row=4, column=1, sticky="e", pady=12)
        self.calc_result = tk.StringVar(value="Enter canonical K3 words to calculate.")
        ttk.Label(page, textvariable=self.calc_result, font=("Cascadia Mono", 13), wraplength=760).grid(row=5, column=0, columnspan=2, sticky="w", pady=(12, 4))
        ttk.Label(page, text="Operands are bounded to 120 characters; the canonical K3 parser owns their syntax.", style="Muted.TLabel", wraplength=740).grid(row=6, column=0, columnspan=2, sticky="w", pady=8)

    def calculate(self) -> None:
        try:
            record = evaluate_k3_operation(self.left.get(), self.right.get(), self.operation.get())
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Invalid K3 operation", str(exc), parent=self)
            self.status.set(f"Input rejected · {exc}")
            return
        self.calc_result.set(record["summary"])
        self._inspect(record["details"])
        self.status.set("Calculation complete · exact K3 result")

    def _build_sheet(self) -> None:
        page = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(page, text="Worksheet")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(2, weight=1)
        bar = ttk.Frame(page)
        bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Button(bar, text="Import CSV", command=self.import_csv).pack(side="left", padx=(0, 6))
        ttk.Button(bar, text="Export CSV", command=self.export_csv).pack(side="left", padx=6)
        ttk.Label(bar, text="A bounded 20 × 12 K3 worksheet · formula bar: =A1+B1, =SUM(A1:B4)", style="Muted.TLabel").pack(side="right")
        formula = ttk.Frame(page)
        formula.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(formula, text="CELL").pack(side="left", padx=(0, 8))
        self.cell_name = tk.StringVar(value="A1")
        ttk.Entry(formula, textvariable=self.cell_name, width=7, state="readonly").pack(side="left")
        ttk.Label(formula, text="FORMULA / VALUE").pack(side="left", padx=(12, 8))
        self.formula_value = tk.StringVar()
        entry = ttk.Entry(formula, textvariable=self.formula_value, font=("Cascadia Mono", 10))
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda _e: self.commit_cell())
        ttk.Button(formula, text="Apply", command=self.commit_cell).pack(side="left", padx=(8, 0))
        tree_frame = ttk.Frame(page)
        tree_frame.grid(row=2, column=0, sticky="nsew")
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        self.sheet = ttk.Treeview(tree_frame, columns=COLUMNS, show="headings", height=20, selectmode="browse")
        for col in COLUMNS:
            self.sheet.heading(col, text=col)
            self.sheet.column(col, width=86, minwidth=68, anchor="e", stretch=True)
        ybar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.sheet.yview)
        xbar = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.sheet.xview)
        self.sheet.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.sheet.grid(row=0, column=0, sticky="nsew")
        ybar.grid(row=0, column=1, sticky="ns")
        xbar.grid(row=1, column=0, sticky="ew")
        self.sheet.bind("<<TreeviewSelect>>", self.select_cell)
        self.sheet.bind("<Double-1>", self.edit_selected_cell)
        self._refresh_sheet()
        ttk.Label(page, text="Double-click a cell or type into the formula bar. Formulas support direct references, + − *, SUM and PRODUCT ranges; no macros or eval.", style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=(8, 0))

    def _refresh_sheet(self) -> None:
        for item in self.sheet.get_children():
            self.sheet.delete(item)
        for row in range(ROWS):
            values = []
            for col in range(COLS):
                ref = _cell_ref(row, col)
                raw = self.cells.get(ref, "")
                if raw.startswith("="):
                    try:
                        shown = evaluate_sheet_formula(raw, self.cells)
                    except (ValueError, ArithmeticError):
                        shown = "#ERR"
                else:
                    shown = raw
                values.append(shown)
            self.sheet.insert("", "end", iid=f"row-{row+1}", text=str(row+1), values=values)

    def select_cell(self, _event=None) -> None:
        selected = self.sheet.selection()
        if not selected:
            return
        row = int(selected[0].split("-")[1]) - 1
        column = self.sheet.identify_column(self.sheet.winfo_pointerx() - self.sheet.winfo_rootx())
        if not column.startswith("#") or int(column[1:]) < 1:
            column = "#1"
        col = min(COLS - 1, int(column[1:]) - 1)
        ref = _cell_ref(row, col)
        self.cell_name.set(ref)
        self.formula_value.set(self.cells.get(ref, ""))

    def edit_selected_cell(self, event) -> None:
        item = self.sheet.identify_row(event.y)
        column = self.sheet.identify_column(event.x)
        if item and column.startswith("#"):
            self.sheet.selection_set(item)
            ref = _cell_ref(int(item.split("-")[1]) - 1, int(column[1:]) - 1)
            self.cell_name.set(ref)
            self.formula_value.set(self.cells.get(ref, ""))
            self.focus_force()

    def commit_cell(self) -> None:
        ref, raw = self.cell_name.get().upper(), self.formula_value.get().strip()
        try:
            _position(ref)
            if len(raw) > MAX_FORMULA:
                raise SheetError(f"Cell content is limited to {MAX_FORMULA} characters.")
            if raw and not raw.startswith("="):
                format_k3(parse_k3(raw))
            elif raw:
                evaluate_sheet_formula(raw, {**self.cells, ref: raw})
            if raw:
                self.cells[ref] = raw
            else:
                self.cells.pop(ref, None)
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Worksheet cell rejected", str(exc), parent=self)
            self.status.set(f"Cell rejected · {exc}")
            return
        self._refresh_sheet()
        self.status.set(f"Updated {ref}")
        self._inspect(f"WORKSHEET CELL\n\n{ref}\nSource: {raw or '(blank)'}\n\nFinite exact K3 value. Formula results do not establish general mathematical claims.")

    def new_sheet(self) -> None:
        self.cells.clear()
        self.sheet_path = None
        self._refresh_sheet()
        self.status.set("New empty K3 worksheet")

    def save_sheet(self) -> None:
        path = self.sheet_path or Path(filedialog.asksaveasfilename(parent=self, title="Save Kaskad worksheet", defaultextension=".kwsheet.json", filetypes=(("Kaskad worksheet", "*.kwsheet.json"), ("JSON", "*.json"))))
        if not path:
            return
        if not isinstance(path, Path):
            path = Path(path)
        payload = {"schema": "kaskad.workbench.sheet.v1", "rows": ROWS, "columns": COLS, "cells": self.cells}
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            temporary = path.with_name(path.name + ".tmp")
            temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(temporary, path)
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc), parent=self)
            return
        self.sheet_path = path
        self.status.set(f"Saved {path.name}")

    def open_sheet(self) -> None:
        chosen = filedialog.askopenfilename(parent=self, title="Open Kaskad worksheet", filetypes=(("Kaskad worksheet", "*.json"), ("All files", "*.*")))
        if not chosen:
            return
        try:
            source_path = Path(chosen)
            if source_path.stat().st_size > 4 * 1024 * 1024:
                raise ValueError("Worksheet files are limited to 4 MiB.")
            payload = json.loads(source_path.read_text(encoding="utf-8"))
            if payload.get("schema") != "kaskad.workbench.sheet.v1" or payload.get("rows") != ROWS or payload.get("columns") != COLS or not isinstance(payload.get("cells"), dict):
                raise ValueError("Unsupported worksheet schema or dimensions.")
            cells = payload["cells"]
            if len(cells) > MAX_CELLS:
                raise ValueError("Worksheet exceeds the 240-cell limit.")
            for ref, raw in cells.items():
                _position(ref)
                if not isinstance(raw, str) or len(raw) > MAX_FORMULA:
                    raise ValueError(f"Invalid source value at {ref}.")
            normalized: dict[str, str] = {}
            for ref, raw in cells.items():
                key = str(ref).upper()
                _position(key)
                if key in normalized:
                    raise ValueError(f"Duplicate normalized cell reference: {key}.")
                normalized[key] = raw
            self.cells = normalized
            for raw in self.cells.values():
                if raw.startswith("="):
                    evaluate_sheet_formula(raw, self.cells)
                elif raw:
                    parse_k3(raw)
            self.sheet_path = Path(chosen)
            self._refresh_sheet()
            self.status.set(f"Opened {Path(chosen).name}")
        except (OSError, ValueError, TypeError, json.JSONDecodeError) as exc:
            messagebox.showerror("Open failed", str(exc), parent=self)

    def import_csv(self) -> None:
        chosen = filedialog.askopenfilename(parent=self, title="Import K3 CSV", filetypes=(("CSV files", "*.csv"), ("All files", "*.*")))
        if not chosen:
            return
        try:
            if Path(chosen).stat().st_size > 4 * 1024 * 1024:
                raise ValueError("CSV import is limited to 4 MiB.")
            imported: dict[str, str] = {}
            with open(chosen, newline="", encoding="utf-8-sig") as stream:
                for r, row in enumerate(csv.reader(stream)):
                    if r >= ROWS:
                        break
                    for c, value in enumerate(row[:COLS]):
                        value = value.strip()
                        if value:
                            if not value.startswith("="):
                                parse_k3(value)
                            imported[_cell_ref(r, c)] = value
            for value in imported.values():
                if value.startswith("="):
                    evaluate_sheet_formula(value, imported)
            self.cells = imported
            self.sheet_path = None
            self._refresh_sheet()
            self.status.set(f"Imported {len(imported)} cells from CSV")
        except (OSError, ValueError, csv.Error) as exc:
            messagebox.showerror("CSV import failed", str(exc), parent=self)

    def export_csv(self) -> None:
        chosen = filedialog.asksaveasfilename(parent=self, title="Export worksheet CSV", defaultextension=".csv", filetypes=(("CSV files", "*.csv"),))
        if not chosen:
            return
        try:
            with open(chosen, "w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                for r in range(ROWS):
                    writer.writerow([self.cells.get(_cell_ref(r, c), "") for c in range(COLS)])
            self.status.set(f"Exported worksheet CSV · {Path(chosen).name}")
        except OSError as exc:
            messagebox.showerror("CSV export failed", str(exc), parent=self)

    def _build_matrix(self) -> None:
        page = ttk.Frame(self.tabs, padding=16)
        self.tabs.add(page, text="Matrix Lab")
        page.columnconfigure(0, weight=1)
        ttk.Label(page, text="Exact K3 matrix laboratory", font=("Segoe UI Semibold", 17)).grid(row=0, column=0, sticky="w", pady=(0, 12))
        split = ttk.Frame(page)
        split.grid(row=1, column=0, sticky="nsew")
        split.columnconfigure(0, weight=1)
        split.columnconfigure(1, weight=1)
        self.matrix_a = tk.Text(split, height=9, bg=self.palette["canvas"], fg=self.palette["text"], insertbackground=self.palette["accent"], font=("Cascadia Mono", 10), relief="flat")
        self.matrix_b = tk.Text(split, height=9, bg=self.palette["canvas"], fg=self.palette["text"], insertbackground=self.palette["accent"], font=("Cascadia Mono", 10), relief="flat")
        self.matrix_a.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        self.matrix_b.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self.matrix_a.insert("1.0", "1, 2\n3, 4")
        self.matrix_b.insert("1.0", "5, 6\n7, 8")
        ttk.Label(split, text="MATRIX A · comma or space separated", style="Muted.TLabel").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Label(split, text="MATRIX B", style="Muted.TLabel").grid(row=1, column=1, sticky="w", pady=6)
        controls = ttk.Frame(page)
        controls.grid(row=2, column=0, sticky="ew", pady=8)
        self.matrix_action = tk.StringVar(value="multiply")
        ttk.Combobox(controls, textvariable=self.matrix_action, state="readonly", values=("add", "multiply", "transpose", "determinant"), width=16).pack(side="left")
        ttk.Button(controls, text="Run matrix operation", style="Accent.TButton", command=self.calculate_matrix).pack(side="left", padx=10)
        self.matrix_output = tk.Text(page, height=10, bg=self.palette["canvas"], fg=self.palette["text"], font=("Cascadia Mono", 10), relief="flat")
        self.matrix_output.grid(row=3, column=0, sticky="nsew")
        ttk.Label(page, text="Input values use the canonical exact K3 integer grammar. Dimensions are bounded to 8 × 8; determinants to 5 × 5.", style="Muted.TLabel", wraplength=800).grid(row=4, column=0, sticky="w", pady=8)

    def calculate_matrix(self) -> None:
        try:
            left = parse_matrix(self.matrix_a.get("1.0", "end-1c"))
            action = self.matrix_action.get()
            right = parse_matrix(self.matrix_b.get("1.0", "end-1c")) if action in {"add", "multiply"} else None
            result = matrix_operation(left, action, right)
        except (TypeError, ValueError, ArithmeticError) as exc:
            self.status.set(f"Matrix operation rejected · {exc}")
            messagebox.showerror("Matrix operation rejected", str(exc), parent=self)
            return
        rendered = "\n".join("  ".join(format_k3(value) for value in row) for row in result)
        self.matrix_output.delete("1.0", "end")
        self.matrix_output.insert("1.0", rendered)
        self._inspect(f"MATRIX RECEIPT\n\nOperation: {action}\nDimensions: {len(result)} × {len(result[0])}\n\n{rendered}\n\nExact finite integer computation; not a proof of a general matrix identity.")
        self.status.set(f"Matrix operation complete · {action}")

    def _build_plot(self) -> None:
        page = ttk.Frame(self.tabs, padding=16)
        self.tabs.add(page, text="Plot Studio")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(2, weight=1)
        ttk.Label(page, text="Finite-data plot", font=("Segoe UI Semibold", 17)).grid(row=0, column=0, sticky="w")
        fields = ttk.Frame(page)
        fields.grid(row=1, column=0, sticky="ew", pady=8)
        self.plot_x = tk.StringVar(value="0, 1, 2, 3, 4")
        self.plot_y = tk.StringVar(value="0, 1, 4, 9, 16")
        ttk.Label(fields, text="X").pack(side="left")
        ttk.Entry(fields, textvariable=self.plot_x, width=34).pack(side="left", padx=(5, 16))
        ttk.Label(fields, text="Y").pack(side="left")
        ttk.Entry(fields, textvariable=self.plot_y, width=34).pack(side="left", padx=5)
        ttk.Button(fields, text="Draw", style="Accent.TButton", command=self.draw_plot).pack(side="right")
        self.plot_canvas = tk.Canvas(page, bg=self.palette["canvas"], highlightthickness=1, highlightbackground=self.palette["border"])
        self.plot_canvas.grid(row=2, column=0, sticky="nsew")
        ttk.Label(page, text="Each coordinate is a canonical K3 integer. Screen pixels are a visualization projection only.", style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=8)
        self.plot_canvas.bind("<Configure>", lambda _e: self._render_plot())

    def _parse_plot(self, raw: str) -> list[int]:
        tokens = [part.strip() for part in re.split(r"[,;\s]+", raw.strip()) if part.strip()]
        if not 2 <= len(tokens) <= 2000 or any(len(item) > 120 for item in tokens):
            raise ValueError("Enter between 2 and 2,000 K3 integer coordinates (120 characters per value).")
        return [parse_k3(token) for token in tokens]

    def draw_plot(self) -> None:
        try:
            x_values, y_values = self._parse_plot(self.plot_x.get()), self._parse_plot(self.plot_y.get())
            if len(x_values) != len(y_values):
                raise ValueError("X and Y must contain the same number of values.")
            self.plot_values = (x_values, y_values)
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Plot input rejected", str(exc), parent=self)
            return
        self._render_plot()
        self.status.set(f"Rendered {len(x_values)} exact K3 plot points")
        self._inspect(f"PLOT RECEIPT\n\nPoints: {len(x_values)}\nX: {format_k3(min(x_values))} … {format_k3(max(x_values))}\nY: {format_k3(min(y_values))} … {format_k3(max(y_values))}\n\nThe stored coordinates remain exact K3 integers. Pixel mapping is visual only.")

    def _render_plot(self) -> None:
        canvas = self.plot_canvas
        canvas.delete("all")
        width, height = max(260, canvas.winfo_width()), max(180, canvas.winfo_height())
        left, right, top, bottom = 58, width - 24, 22, height - 42
        canvas.create_rectangle(left, top, right, bottom, outline=self.palette["border"])
        for step in range(1, 6):
            y = top + (bottom - top) * step / 6
            canvas.create_line(left, y, right, y, fill=self.palette["border"], dash=(2, 4))
        if not hasattr(self, "plot_values"):
            canvas.create_text(left + 14, top + 16, anchor="nw", text="Enter X/Y values and draw a finite-data plot.", fill=self.palette["muted"], font=("Segoe UI", 10))
            return
        xs, ys = self.plot_values
        xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
        if xmin == xmax: xmin, xmax = xmin - 1, xmax + 1
        if ymin == ymax: ymin, ymax = ymin - 1, ymax + 1
        coords = []
        for x, y in zip(xs, ys):
            # Integer normalization keeps even 120-character K3 values safe.
            px = left + ((x - xmin) * (right - left) // (xmax - xmin))
            py = bottom - ((y - ymin) * (bottom - top) // (ymax - ymin))
            coords.extend((px, py))
        if len(coords) >= 4:
            canvas.create_line(*coords, fill=self.palette["accent"], width=2)
        for index in range(0, len(coords), 2):
            x, y = coords[index], coords[index + 1]
            canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill=self.palette["accent"], outline=self.palette["page"])
        canvas.create_text(left, height - 16, anchor="w", text=f"X  {format_k3(xmin)} … {format_k3(xmax)}", fill=self.palette["muted"], font=("Cascadia Mono", 8))
        canvas.create_text(right, height - 16, anchor="e", text=f"Y  {format_k3(ymin)} … {format_k3(ymax)}", fill=self.palette["muted"], font=("Cascadia Mono", 8))

    def _build_research(self) -> None:
        page = ttk.Frame(self.tabs, padding=14)
        self.tabs.add(page, text="Research")
        page.columnconfigure(1, weight=1)
        page.rowconfigure(0, weight=1)
        sources = (
            ("Research index", "docs/INDEX.md"),
            ("K3 canonical syntax", "docs/K3_CANONICAL_SYNTAX.md"),
            ("K3 reference vectors", "docs/K3_REFERENCE_VECTORS.json"),
            ("Formal proof framework", "docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md"),
            ("Development status", "docs/DEVELOPMENT_STATUS.md"),
        )
        self.research_sources = sources
        self.research_list = tk.Listbox(page, bg=self.palette["surface"], fg=self.palette["text"], selectbackground=self.palette["selection"], relief="flat", width=30)
        self.research_list.grid(row=0, column=0, sticky="nsw", padx=(0, 10))
        for label, _ in sources:
            self.research_list.insert("end", label)
        self.research_view = tk.Text(page, bg=self.palette["canvas"], fg=self.palette["text"], relief="flat", wrap="word", font=("Segoe UI", 10), padx=12, pady=12)
        self.research_view.grid(row=0, column=1, sticky="nsew")
        self.research_list.bind("<<ListboxSelect>>", self.open_research_source)

    def open_research_source(self, _event=None) -> None:
        selected = self.research_list.curselection()
        if not selected:
            return
        label, relative = self.research_sources[selected[0]]
        path = ROOT / relative
        try:
            if not path.is_file() or path.stat().st_size > 4 * 1024 * 1024:
                raise ValueError("Source is missing or exceeds the 4 MiB reader limit.")
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError, ValueError) as exc:
            content = f"Unable to open {relative}.\n\n{exc}\n\nOpen this canonical record from the Kaskad repository to inspect its complete provenance."
        self.research_view.delete("1.0", "end")
        self.research_view.insert("1.0", content)
        self._inspect(f"RESEARCH SOURCE\n\n{label}\n{relative}\n\nRead-only projection. The repository record remains canonical.")
        self.status.set(f"Opened research source · {relative}")


if __name__ == "__main__":
    KaskadWorkbench().mainloop()