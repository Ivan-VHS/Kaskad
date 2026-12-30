"""K3 spreadsheet and numeric lab pages for the native Kaskad Workbench."""
from __future__ import annotations

import csv
import json
import os
import re
import sys
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from kaskad_k3 import format_k3, parse_k3

ROWS, COLS = 20, 12
COLUMNS = tuple(chr(65 + i) for i in range(COLS))
CELL = re.compile(r"^([A-L])([1-9][0-9]?)$", re.I)
ATOM = re.compile(r"^([A-L][1-9][0-9]?)(?:\s*([+*\-])\s*([A-L][1-9][0-9]?))?$", re.I)
RANGE = re.compile(r"^(SUM|PRODUCT)\(\s*([A-L][1-9][0-9]?):([A-L][1-9][0-9]?)\s*\)$", re.I)
ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
MAX_CELLS, MAX_FORMULA, MAX_FILE = ROWS * COLS, 128, 4 * 1024 * 1024


def cell_ref(row: int, col: int) -> str:
    return f"{COLUMNS[col]}{row + 1}"


def cell_position(reference: str) -> tuple[int, int]:
    match = CELL.fullmatch(reference.strip())
    if not match:
        raise ValueError(f"Invalid cell reference: {reference!r}")
    row, col = int(match.group(2)) - 1, ord(match.group(1).upper()) - 65
    if not 0 <= row < ROWS:
        raise ValueError(f"Cell row must be between 1 and {ROWS}")
    return row, col


def evaluate_sheet_formula(expression: str, cells: dict[str, str]) -> str:
    """Closed K3 formula grammar; no eval, scripting or macros."""
    raw = expression.strip()
    if not raw.startswith("="):
        return format_k3(parse_k3(raw)) if raw else ""
    formula = raw[1:].strip()
    if len(formula) > MAX_FORMULA:
        raise ValueError(f"Formula is limited to {MAX_FORMULA} characters")
    visiting: set[str] = set()

    def resolve(reference: str) -> int:
        key = reference.upper()
        if key in visiting:
            raise ValueError(f"Circular reference at {key}")
        visiting.add(key)
        value = cells.get(key, "").strip()
        try:
            if not value:
                return 0
            return parse_k3(evaluate(value)) if value.startswith("=") else parse_k3(value)
        finally:
            visiting.remove(key)

    def evaluate(source: str) -> str:
        span = RANGE.fullmatch(source)
        if span:
            r0, c0 = cell_position(span.group(2))
            r1, c1 = cell_position(span.group(3))
            if r1 < r0 or c1 < c0:
                raise ValueError("Range end must not precede start")
            values = [resolve(cell_ref(r, c)) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)]
            total = 0 if span.group(1).upper() == "SUM" else 1
            for value in values:
                total = total + value if span.group(1).upper() == "SUM" else total * value
            return format_k3(total)
        atom = ATOM.fullmatch(source)
        if not atom:
            raise ValueError("Allowed: =A1, =A1+B1, =A1-B1, =A1*B1, =SUM(A1:B4), =PRODUCT(A1:B4)")
        left = resolve(atom.group(1))
        if not atom.group(2):
            return format_k3(left)
        right = resolve(atom.group(3))
        return format_k3({"+": left + right, "-": left - right, "*": left * right}[atom.group(2)])

    return evaluate(formula)


def parse_matrix(source: str) -> list[list[int]]:
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    if not 1 <= len(lines) <= 8:
        raise ValueError("Matrix must contain 1–8 rows")
    matrix = []
    for line in lines:
        tokens = [item for item in re.split(r"[,;\s]+", line) if item]
        if not 1 <= len(tokens) <= 8:
            raise ValueError("Each row must contain 1–8 values")
        matrix.append([parse_k3(token) for token in tokens])
    if len({len(row) for row in matrix}) != 1:
        raise ValueError("Matrix rows must have equal lengths")
    return matrix


def matrix_operation(a: list[list[int]], operation: str, b: list[list[int]] | None = None) -> list[list[int]]:
    rows, cols = len(a), len(a[0]) if a else 0
    if not 1 <= rows <= 8 or not 1 <= cols <= 8 or any(len(row) != cols for row in a):
        raise ValueError("Matrix A must be rectangular and no larger than 8 × 8")
    if operation == "transpose":
        return [[a[r][c] for r in range(rows)] for c in range(cols)]
    if operation == "determinant":
        if rows != cols or rows > 5:
            raise ValueError("Determinants are limited to square matrices up to 5 × 5")
        def det(m: list[list[int]]) -> int:
            if len(m) == 1:
                return m[0][0]
            return sum((-1) ** c * m[0][c] * det([r[:c] + r[c + 1:] for r in m[1:]]) for c in range(len(m)))
        return [[det(a)]]
    if b is None:
        raise ValueError("Matrix B is required")
    br, bc = len(b), len(b[0]) if b else 0
    if not 1 <= br <= 8 or not 1 <= bc <= 8 or any(len(row) != bc for row in b):
        raise ValueError("Matrix B must be rectangular and no larger than 8 × 8")
    if operation == "add":
        if (rows, cols) != (br, bc):
            raise ValueError("Addition requires equal matrix dimensions")
        return [[a[r][c] + b[r][c] for c in range(cols)] for r in range(rows)]
    if operation == "multiply":
        if cols != br:
            raise ValueError("Multiplication requires columns(A) = rows(B)")
        return [[sum(a[r][k] * b[k][c] for k in range(cols)) for c in range(bc)] for r in range(rows)]
    raise ValueError(f"Unsupported operation: {operation}")


class WorkbenchLabMixin:
    def _build_workbench_lab_tabs(self, notebook: ttk.Notebook) -> None:
        self._sheet_cells = getattr(self, "_sheet_cells", {})
        self._sheet_path = getattr(self, "_sheet_path", None)
        self._plot_values = getattr(self, "_plot_values", None)
        self._build_sheet_page(notebook)
        self._build_matrix_page(notebook)
        self._build_plot_page(notebook)
        self._build_research_page(notebook)

    def _build_sheet_page(self, book: ttk.Notebook) -> None:
        page = ttk.Frame(book, style="Panel.TFrame", padding=14)
        book.add(page, text="Worksheet")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(3, weight=1)
        bar = ttk.Frame(page, style="Panel.TFrame")
        bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        for label, callback in (("New", self._sheet_new), ("Open…", self._sheet_open),
                                ("Save", self._sheet_save), ("Import CSV", self._sheet_import),
                                ("Export CSV", self._sheet_export)):
            ttk.Button(bar, text=label, command=callback).pack(side="left", padx=(0, 6))
        ttk.Label(page, text="20 × 12 K3 worksheet · direct references · SUM / PRODUCT · CSV",
                  style="Muted.TLabel").grid(row=1, column=0, sticky="w", pady=(0, 8))
        formula = ttk.Frame(page, style="Panel.TFrame")
        formula.grid(row=2, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(formula, text="CELL", style="Eyebrow.TLabel").pack(side="left", padx=(0, 8))
        self._sheet_ref = tk.StringVar(value="A1")
        ttk.Entry(formula, textvariable=self._sheet_ref, width=7, state="readonly").pack(side="left")
        ttk.Label(formula, text="FORMULA / VALUE", style="Eyebrow.TLabel").pack(side="left", padx=(12, 8))
        self._sheet_input = tk.StringVar()
        entry = ttk.Entry(formula, textvariable=self._sheet_input, font=("Cascadia Mono", 10))
        entry.pack(side="left", fill="x", expand=True)
        entry.bind("<Return>", lambda _event: self._sheet_commit())
        ttk.Button(formula, text="Apply", style="Accent.TButton", command=self._sheet_commit).pack(side="left", padx=(8, 0))
        grid = ttk.Frame(page, style="Panel.TFrame")
        grid.grid(row=3, column=0, sticky="nsew")
        grid.rowconfigure(0, weight=1)
        grid.columnconfigure(0, weight=1)
        self._sheet_tree = ttk.Treeview(grid, columns=COLUMNS, show="tree headings", height=17)
        self._sheet_tree.heading("#0", text="#")
        self._sheet_tree.column("#0", width=42, minwidth=38, stretch=False, anchor="center")
        for col in COLUMNS:
            self._sheet_tree.heading(col, text=col)
            self._sheet_tree.column(col, width=78, minwidth=56, stretch=True, anchor="e")
        ybar = ttk.Scrollbar(grid, orient="vertical", command=self._sheet_tree.yview)
        xbar = ttk.Scrollbar(grid, orient="horizontal", command=self._sheet_tree.xview)
        self._sheet_tree.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self._sheet_tree.grid(row=0, column=0, sticky="nsew")
        ybar.grid(row=0, column=1, sticky="ns")
        xbar.grid(row=1, column=0, sticky="ew")
        self._sheet_tree.bind("<<TreeviewSelect>>", self._sheet_select)
        self._sheet_tree.bind("<Double-1>", self._sheet_double)
        ttk.Label(page, text="Formulas: =A1+B1 · =SUM(A1:B4) · =PRODUCT(A1:B4). No macros or arbitrary code.",
                  style="Muted.TLabel").grid(row=4, column=0, sticky="w", pady=(8, 0))
        self._sheet_refresh()

    def _sheet_refresh(self) -> None:
        for item in self._sheet_tree.get_children():
            self._sheet_tree.delete(item)
        for row in range(ROWS):
            values = []
            for col in range(COLS):
                raw = self._sheet_cells.get(cell_ref(row, col), "")
                try:
                    shown = evaluate_sheet_formula(raw, self._sheet_cells) if raw else ""
                except (TypeError, ValueError, ArithmeticError):
                    shown = "#ERR"
                values.append(shown)
            self._sheet_tree.insert("", "end", iid=f"r{row + 1}", text=str(row + 1), values=values)

    def _sheet_select(self, _event=None) -> None:
        selected = self._sheet_tree.selection()
        if not selected:
            return
        row = int(selected[0][1:]) - 1
        column = self._sheet_tree.identify_column(self._sheet_tree.winfo_pointerx() - self._sheet_tree.winfo_rootx())
        col = int(column[1:]) - 1 if column.startswith("#") else 0
        ref = cell_ref(row, max(0, min(COLS - 1, col)))
        self._sheet_ref.set(ref)
        self._sheet_input.set(self._sheet_cells.get(ref, ""))

    def _sheet_double(self, event) -> None:
        item, column = self._sheet_tree.identify_row(event.y), self._sheet_tree.identify_column(event.x)
        if item and column.startswith("#") and int(column[1:]) > 0:
            ref = cell_ref(int(item[1:]) - 1, int(column[1:]) - 1)
            self._sheet_tree.selection_set(item)
            self._sheet_ref.set(ref)
            self._sheet_input.set(self._sheet_cells.get(ref, ""))

    def _sheet_commit(self) -> None:
        ref, raw = self._sheet_ref.get().upper(), self._sheet_input.get().strip()
        try:
            cell_position(ref)
            if len(raw) > MAX_FORMULA:
                raise ValueError("Cell content exceeds 128 characters")
            proposed = dict(self._sheet_cells)
            if raw:
                proposed[ref] = raw
                evaluate_sheet_formula(raw, proposed) if raw.startswith("=") else parse_k3(raw)
            else:
                proposed.pop(ref, None)
            self._sheet_cells = proposed
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Worksheet cell rejected", str(exc), parent=self)
            self.status_text.set(f"Cell rejected · {exc}")
            return
        self._sheet_refresh()
        self.status_text.set(f"Worksheet · {ref} updated")

    def _sheet_new(self) -> None:
        self._sheet_cells, self._sheet_path = {}, None
        self._sheet_refresh()
        self.status_text.set("New K3 worksheet")

    def _sheet_save(self) -> None:
        selected = self._sheet_path or filedialog.asksaveasfilename(
            parent=self, title="Save Kaskad worksheet", defaultextension=".kwsheet.json",
            filetypes=(("Kaskad worksheet", "*.kwsheet.json"), ("JSON", "*.json")))
        if not selected:
            return
        path = Path(selected)
        payload = {"schema": "kaskad.workbench.sheet.v1", "rows": ROWS, "columns": COLS, "cells": self._sheet_cells}
        temporary = path.with_name(path.name + ".tmp")
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(temporary, path)
        except OSError as exc:
            messagebox.showerror("Save failed", str(exc), parent=self)
            return
        self._sheet_path = path
        self.status_text.set(f"Saved · {path.name}")

    def _sheet_open(self) -> None:
        selected = filedialog.askopenfilename(parent=self, title="Open Kaskad worksheet",
            filetypes=(("Kaskad worksheet", "*.kwsheet.json"), ("JSON", "*.json")))
        if not selected:
            return
        path = Path(selected)
        try:
            if path.stat().st_size > MAX_FILE:
                raise ValueError("Worksheet is limited to 4 MiB")
            data = json.loads(path.read_text(encoding="utf-8"))
            if (not isinstance(data, dict) or data.get("schema") != "kaskad.workbench.sheet.v1"
                    or data.get("rows") != ROWS or data.get("columns") != COLS
                    or not isinstance(data.get("cells"), dict)):
                raise ValueError("Unsupported worksheet schema")
            if len(data["cells"]) > MAX_CELLS:
                raise ValueError("Worksheet exceeds the 240-cell limit")
            loaded: dict[str, str] = {}
            for reference, raw in data["cells"].items():
                key = str(reference).upper()
                cell_position(key)
                if key in loaded or not isinstance(raw, str) or len(raw) > MAX_FORMULA:
                    raise ValueError(f"Invalid cell: {key}")
                loaded[key] = raw
            for raw in loaded.values():
                if raw.startswith("="):
                    evaluate_sheet_formula(raw, loaded)
                elif raw:
                    parse_k3(raw)
        except (OSError, UnicodeError, json.JSONDecodeError, TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Open failed", str(exc), parent=self)
            return
        self._sheet_cells, self._sheet_path = loaded, path
        self._sheet_refresh()
        self.status_text.set(f"Opened · {path.name}")

    def _sheet_import(self) -> None:
        selected = filedialog.askopenfilename(parent=self, title="Import K3 CSV",
            filetypes=(("CSV", "*.csv"), ("All files", "*.*")))
        if not selected:
            return
        try:
            path = Path(selected)
            if path.stat().st_size > MAX_FILE:
                raise ValueError("CSV is limited to 4 MiB")
            loaded: dict[str, str] = {}
            with path.open("r", newline="", encoding="utf-8-sig") as stream:
                for row, values in enumerate(csv.reader(stream)):
                    if row >= ROWS:
                        break
                    for col, value in enumerate(values[:COLS]):
                        value = value.strip()
                        if value:
                            if not value.startswith("="):
                                parse_k3(value)
                            loaded[cell_ref(row, col)] = value
            for value in loaded.values():
                if value.startswith("="):
                    evaluate_sheet_formula(value, loaded)
        except (OSError, UnicodeError, csv.Error, TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("CSV import failed", str(exc), parent=self)
            return
        self._sheet_cells, self._sheet_path = loaded, None
        self._sheet_refresh()
        self.status_text.set(f"Imported {len(loaded)} CSV cells")

    def _sheet_export(self) -> None:
        selected = filedialog.asksaveasfilename(parent=self, title="Export K3 CSV",
            defaultextension=".csv", filetypes=(("CSV", "*.csv"),))
        if not selected:
            return
        try:
            with open(selected, "w", newline="", encoding="utf-8") as stream:
                writer = csv.writer(stream)
                for row in range(ROWS):
                    writer.writerow([self._sheet_cells.get(cell_ref(row, col), "") for col in range(COLS)])
        except OSError as exc:
            messagebox.showerror("CSV export failed", str(exc), parent=self)
            return
        self.status_text.set(f"Exported · {Path(selected).name}")

    def _build_matrix_page(self, book: ttk.Notebook) -> None:
        page = ttk.Frame(book, style="Panel.TFrame", padding=16)
        book.add(page, text="Matrix Lab")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(3, weight=1)
        ttk.Label(page, text="EXACT FINITE MATRIX OPERATIONS", style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w")
        pair = ttk.Frame(page, style="Panel.TFrame")
        pair.grid(row=1, column=0, sticky="ew", pady=10)
        pair.columnconfigure(0, weight=1)
        pair.columnconfigure(1, weight=1)
        self._matrix_a = tk.Text(pair, height=7, font=("Cascadia Mono", 10), wrap="none",
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            insertbackground=self._palette["accent"], relief="flat")
        self._matrix_b = tk.Text(pair, height=7, font=("Cascadia Mono", 10), wrap="none",
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            insertbackground=self._palette["accent"], relief="flat")
        self._matrix_a.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        self._matrix_b.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        self._matrix_a.insert("1.0", "1, 2\n3, 4")
        self._matrix_b.insert("1.0", "5, 6\n7, 8")
        ttk.Label(pair, text="MATRIX A · K3 words", style="Muted.TLabel").grid(row=1, column=0, sticky="w")
        ttk.Label(pair, text="MATRIX B · K3 words", style="Muted.TLabel").grid(row=1, column=1, sticky="w")
        controls = ttk.Frame(page, style="Panel.TFrame")
        controls.grid(row=2, column=0, sticky="ew", pady=6)
        self._matrix_action = tk.StringVar(value="multiply")
        ttk.Combobox(controls, textvariable=self._matrix_action, state="readonly",
            values=("add", "multiply", "transpose", "determinant"), width=16).pack(side="left")
        ttk.Button(controls, text="Run", style="Accent.TButton", command=self._matrix_run).pack(side="left", padx=10)
        self._matrix_output = tk.Text(page, height=8, font=("Cascadia Mono", 10), wrap="none",
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            insertbackground=self._palette["accent"], relief="flat")
        self._matrix_output.grid(row=3, column=0, sticky="nsew")
        ttk.Label(page, text="Matrices up to 8 × 8; determinants up to 5 × 5. Finite results are not proofs.",
            style="Muted.TLabel").grid(row=4, column=0, sticky="w", pady=(8, 0))

    def _matrix_run(self) -> None:
        action = self._matrix_action.get()
        try:
            a = parse_matrix(self._matrix_a.get("1.0", "end-1c"))
            b = parse_matrix(self._matrix_b.get("1.0", "end-1c")) if action in {"add", "multiply"} else None
            result = matrix_operation(a, action, b)
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Matrix operation rejected", str(exc), parent=self)
            self.status_text.set(f"Matrix rejected · {exc}")
            return
        rendered = "\n".join("  ".join(format_k3(v) for v in row) for row in result)
        self._matrix_output.delete("1.0", "end")
        self._matrix_output.insert("1.0", rendered)
        self.status_text.set(f"Matrix Lab · {action}")

    def _build_plot_page(self, book: ttk.Notebook) -> None:
        page = ttk.Frame(book, style="Panel.TFrame", padding=16)
        book.add(page, text="Plot Studio")
        page.columnconfigure(0, weight=1)
        page.rowconfigure(2, weight=1)
        ttk.Label(page, text="FINITE K3 DATA PLOT", style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w")
        fields = ttk.Frame(page, style="Panel.TFrame")
        fields.grid(row=1, column=0, sticky="ew", pady=10)
        self._plot_x = tk.StringVar(value="0, 1, 2, 3, 4")
        self._plot_y = tk.StringVar(value="0, 1, 4, 9, 16")
        ttk.Label(fields, text="X", style="Eyebrow.TLabel").pack(side="left")
        ttk.Entry(fields, textvariable=self._plot_x, width=28).pack(side="left", padx=(6, 12))
        ttk.Label(fields, text="Y", style="Eyebrow.TLabel").pack(side="left")
        ttk.Entry(fields, textvariable=self._plot_y, width=28).pack(side="left", padx=6)
        ttk.Button(fields, text="Draw", style="Accent.TButton", command=self._plot_draw).pack(side="right")
        self._plot_canvas = tk.Canvas(page, background=self._palette["surfaceRaised"],
            highlightthickness=1, highlightbackground=self._palette["border"])
        self._plot_canvas.grid(row=2, column=0, sticky="nsew")
        ttk.Label(page, text="Source coordinates remain exact K3 integers; only screen pixels are projected.",
            style="Muted.TLabel").grid(row=3, column=0, sticky="w", pady=(8, 0))
        self._plot_canvas.bind("<Configure>", lambda _event: self._plot_render())

    def _plot_draw(self) -> None:
        try:
            def parse_values(source: str) -> list[int]:
                tokens = [v for v in re.split(r"[,;\s]+", source.strip()) if v]
                if not 2 <= len(tokens) <= 2000 or any(len(v) > 120 for v in tokens):
                    raise ValueError("Enter 2–2,000 values, up to 120 characters each")
                return [parse_k3(v) for v in tokens]
            xs, ys = parse_values(self._plot_x.get()), parse_values(self._plot_y.get())
            if len(xs) != len(ys):
                raise ValueError("X and Y lengths must match")
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Plot input rejected", str(exc), parent=self)
            return
        self._plot_values = (xs, ys)
        self._plot_render()
        self.status_text.set(f"Plot Studio · {len(xs)} points")

    def _plot_render(self) -> None:
        canvas = getattr(self, "_plot_canvas", None)
        if canvas is None:
            return
        canvas.delete("all")
        width, height = max(260, canvas.winfo_width()), max(180, canvas.winfo_height())
        left, right, top, bottom = 50, width - 20, 20, height - 38
        p = self._palette
        canvas.create_rectangle(left, top, right, bottom, outline=p["border"])
        for step in range(1, 6):
            y = top + (bottom - top) * step // 6
            canvas.create_line(left, y, right, y, fill=p["border"], dash=(2, 4))
        if self._plot_values is None:
            canvas.create_text(left + 12, top + 14, anchor="nw",
                text="Enter X/Y values and draw a finite-data plot.", fill=p["textMuted"])
            return
        xs, ys = self._plot_values
        xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
        if xmin == xmax:
            xmin, xmax = xmin - 1, xmax + 1
        if ymin == ymax:
            ymin, ymax = ymin - 1, ymax + 1
        points = []
        for x, y in zip(xs, ys):
            points.extend((left + (x - xmin) * (right - left) // (xmax - xmin),
                           bottom - (y - ymin) * (bottom - top) // (ymax - ymin)))
        if len(points) >= 4:
            canvas.create_line(*points, fill=p["accent"], width=2)
        for index in range(0, len(points), 2):
            x, y = points[index:index + 2]
            canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill=p["accent"], outline=p["surface"])

    def _build_research_page(self, book: ttk.Notebook) -> None:
        page = ttk.Frame(book, style="Panel.TFrame", padding=14)
        book.add(page, text="Research")
        page.columnconfigure(1, weight=1)
        page.rowconfigure(0, weight=1)
        self._research_sources = (
            ("Research index", "docs/INDEX.md"),
            ("K3 canonical syntax", "docs/K3_CANONICAL_SYNTAX.md"),
            ("K3 reference vectors", "docs/K3_REFERENCE_VECTORS.json"),
            ("Formal proof framework", "docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md"),
            ("Development status", "docs/DEVELOPMENT_STATUS.md"),
        )
        self._research_list = tk.Listbox(page, width=28, activestyle="none",
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            selectbackground=self._palette["selection"], selectforeground=self._palette["text"],
            highlightthickness=1, highlightbackground=self._palette["border"], relief="flat")
        self._research_list.grid(row=0, column=0, sticky="nsw", padx=(0, 10))
        for label, _path in self._research_sources:
            self._research_list.insert("end", label)
        self._research_view = tk.Text(page, wrap="word", font=("Segoe UI", self._font_size),
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            insertbackground=self._palette["accent"], relief="flat")
        self._research_view.grid(row=0, column=1, sticky="nsew")
        self._research_list.bind("<<ListboxSelect>>", self._research_open)

    def _research_open(self, _event=None) -> None:
        selected = self._research_list.curselection()
        if not selected:
            return
        label, relative = self._research_sources[selected[0]]
        path = ROOT / relative
        try:
            if not path.is_file() or path.stat().st_size > MAX_FILE:
                raise ValueError("Research document is missing or exceeds 4 MiB")
            content = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError, ValueError) as exc:
            content = f"Unable to open {relative}\n\n{exc}\n\nThe repository remains canonical."
        self._research_view.delete("1.0", "end")
        self._research_view.insert("1.0", content)
        self.status_text.set(f"Research · {label}")
