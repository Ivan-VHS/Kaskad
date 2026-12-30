"""Native Tk/ttk views for Kaskad Worksheet, Matrix Lab and Plot Studio."""
from __future__ import annotations

import json
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from .labs import (
    K3LabError, Worksheet, build_plot_points, export_csv, import_csv,
    load_worksheet, matrix_add, matrix_determinant, matrix_multiply,
    matrix_transpose, save_worksheet,
)


class KaskadMathLabs(ttk.Frame):
    """A native, bounded implementation of the v0.3 mathematical lab tabs."""

    def __init__(self, master: tk.Misc, palette: dict[str, str]) -> None:
        super().__init__(master)
        self.palette = dict(palette)
        self.worksheet = Worksheet()
        self.selected_cell = "A1"
        self._build()

    def _build(self) -> None:
        p = self.palette
        self.configure(style="Page.TFrame")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        tabs = ttk.Notebook(self)
        tabs.grid(row=0, column=0, sticky="nsew")
        self._build_worksheet(ttk.Frame(tabs, style="Page.TFrame", padding=10))
        self._build_matrix(ttk.Frame(tabs, style="Page.TFrame", padding=10))
        self._build_plot(ttk.Frame(tabs, style="Page.TFrame", padding=10))
        tabs.add(self.worksheet_page, text="Worksheet")
        tabs.add(self.matrix_page, text="Matrix Lab")
        tabs.add(self.plot_page, text="Plot Studio")

    def _status(self, parent: ttk.Frame, row: int) -> tk.StringVar:
        variable = tk.StringVar(value="Ready · exact K3 arithmetic")
        ttk.Label(parent, textvariable=variable, style="Muted.TLabel").grid(
            row=row, column=0, sticky="ew", pady=(7, 0)
        )
        return variable

    def _build_worksheet(self, parent: ttk.Frame) -> None:
        self.worksheet_page = parent
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        toolbar = ttk.Frame(parent, style="Page.TFrame")
        toolbar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        actions = (
            ("New", self._new_sheet), ("Open", self._open_sheet),
            ("Save", self._save_sheet), ("Import CSV", self._import_csv),
            ("Export CSV", self._export_csv), ("Recalculate", self._refresh_sheet),
        )
        for index, (label, command) in enumerate(actions):
            ttk.Button(toolbar, text=label, command=command).pack(side="left", padx=(0, 5))
        formula = ttk.Frame(parent, style="Panel.TFrame", padding=8)
        formula.grid(row=1, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(formula, text="CELL", style="Eyebrow.TLabel").pack(side="left", padx=(0, 6))
        self.cell_label = tk.StringVar(value="A1")
        ttk.Label(formula, textvariable=self.cell_label, style="PanelTitle.TLabel").pack(side="left", padx=(0, 10))
        self.formula_text = tk.StringVar(value="")
        entry = ttk.Entry(formula, textvariable=self.formula_text)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        entry.bind("<Return>", lambda _event: self._apply_formula())
        ttk.Button(formula, text="Apply cell", command=self._apply_formula).pack(side="right")

        grid = ttk.Frame(parent, style="Panel.TFrame", padding=6)
        grid.grid(row=2, column=0, sticky="nsew")
        grid.rowconfigure(0, weight=1)
        grid.columnconfigure(0, weight=1)
        columns = tuple(chr(ord("A") + index) for index in range(12))
        self.sheet_table = ttk.Treeview(grid, columns=columns, show="tree headings", selectmode="browse")
        self.sheet_table.heading("#0", text="ROW")
        for column in columns:
            self.sheet_table.heading(column, text=column)
            self.sheet_table.column(column, width=90, minwidth=64, anchor="e", stretch=True)
        self.sheet_table.column("#0", width=46, minwidth=42, stretch=False, anchor="center")
        for row in range(1, 21):
            self.sheet_table.insert("", "end", iid=f"row-{row}", text=str(row),
                                    values=("",) * 12)
        self.sheet_table.grid(row=0, column=0, sticky="nsew")
        y_scroll = ttk.Scrollbar(grid, orient="vertical", command=self.sheet_table.yview)
        y_scroll.grid(row=0, column=1, sticky="ns")
        x_scroll = ttk.Scrollbar(grid, orient="horizontal", command=self.sheet_table.xview)
        x_scroll.grid(row=1, column=0, sticky="ew")
        self.sheet_table.configure(yscrollcommand=y_scroll.set, xscrollcommand=x_scroll.set)
        self.sheet_table.bind("<<TreeviewSelect>>", self._select_sheet_row)
        self.sheet_table.bind("<ButtonRelease-1>", self._select_sheet_cell)
        self.sheet_table.bind("<Double-1>", self._edit_sheet_cell)
        self.sheet_status = self._status(parent, row=3)
        self._refresh_sheet()

    def _select_sheet_row(self, _event: object) -> None:
        selection = self.sheet_table.selection()
        if not selection:
            return
        row = selection[0].split("-")[-1]
        self.selected_cell = f"A{row}"
        self.cell_label.set(self.selected_cell)
        self.formula_text.set(self.worksheet.source(self.selected_cell))

    def _select_sheet_cell(self, event: object) -> None:
        row_id = self.sheet_table.identify_row(event.y)
        column_id = self.sheet_table.identify_column(event.x)
        if not row_id or not column_id or column_id == "#0":
            return
        try:
            column = int(column_id[1:]) - 1
            row = int(row_id.split("-")[-1])
        except (ValueError, IndexError):
            return
        if not 0 <= column < 12 or not 1 <= row <= 20:
            return
        self.selected_cell = f"{chr(ord('A') + column)}{row}"
        self.cell_label.set(self.selected_cell)
        self.formula_text.set(self.worksheet.source(self.selected_cell))

    def _edit_sheet_cell(self, event: object) -> None:
        self._select_sheet_cell(event)
        self.formula_text.set(self.worksheet.source(self.selected_cell))
        widget = event.widget
        column_id = widget.identify_column(event.x)
        row_id = widget.identify_row(event.y)
        if not row_id or column_id == "#0":
            return
        box = widget.bbox(row_id, column_id)
        if not box:
            return
        editor = ttk.Entry(widget)
        editor.place(x=box[0], y=box[1], width=box[2], height=box[3])
        editor.insert(0, self.worksheet.source(self.selected_cell))
        editor.focus_set()

        def commit(_event: object | None = None) -> None:
            if not editor.winfo_exists():
                return
            try:
                self.worksheet.set_cell(self.selected_cell, editor.get())
                editor.destroy()
                self._refresh_sheet()
                self.formula_text.set(self.worksheet.source(self.selected_cell))
                self.sheet_status.set(f"{self.selected_cell} updated · formula graph valid")
            except K3LabError as exc:
                editor.destroy()
                messagebox.showerror("Cell rejected", str(exc), parent=self)
        editor.bind("<Return>", commit)
        editor.bind("<FocusOut>", commit)
        editor.bind("<Escape>", lambda _event: editor.destroy())

    def _apply_formula(self) -> None:
        try:
            self.worksheet.set_cell(self.selected_cell, self.formula_text.get())
            self._refresh_sheet()
            self.sheet_status.set(f"{self.selected_cell} updated · formula graph valid")
        except K3LabError as exc:
            messagebox.showerror("Cell rejected", str(exc), parent=self)

    def _refresh_sheet(self) -> None:
        try:
            evaluated = self.worksheet.evaluate_all()
        except K3LabError as exc:
            self.sheet_status.set(f"Formula error · {exc}")
            return
        for row in range(1, 21):
            values = []
            for column in range(12):
                address = f"{chr(ord('A') + column)}{row}"
                values.append(evaluated.get(address, ""))
            self.sheet_table.item(f"row-{row}", values=values)

    def _new_sheet(self) -> None:
        if self.worksheet.cells and not messagebox.askyesno("New worksheet", "Discard current unsaved worksheet inputs?", parent=self):
            return
        self.worksheet = Worksheet()
        self._refresh_sheet()
        self.formula_text.set("")
        self.sheet_status.set("New 20 × 12 worksheet")

    def _open_sheet(self) -> None:
        path = filedialog.askopenfilename(parent=self, title="Open Kaskad worksheet",
                                          filetypes=(("Kaskad worksheet", "*.kwsheet.json"), ("JSON", "*.json")))
        if not path:
            return
        try:
            self.worksheet = load_worksheet(path)
            self._refresh_sheet()
            self.sheet_status.set(f"Opened {Path(path).name}")
        except K3LabError as exc:
            messagebox.showerror("Worksheet could not be opened", str(exc), parent=self)

    def _save_sheet(self) -> None:
        path = filedialog.asksaveasfilename(parent=self, title="Save Kaskad worksheet",
                                            defaultextension=".kwsheet.json",
                                            filetypes=(("Kaskad worksheet", "*.kwsheet.json"),))
        if not path:
            return
        try:
            save_worksheet(self.worksheet, path)
            self.sheet_status.set(f"Saved atomically · {Path(path).name}")
        except K3LabError as exc:
            messagebox.showerror("Worksheet could not be saved", str(exc), parent=self)

    def _import_csv(self) -> None:
        path = filedialog.askopenfilename(parent=self, title="Import CSV",
                                          filetypes=(("CSV files", "*.csv"),))
        if not path:
            return
        try:
            content = Path(path).read_text(encoding="utf-8")
            self.worksheet = import_csv(content)
            self._refresh_sheet()
            self.sheet_status.set(f"Imported {Path(path).name}")
        except (OSError, UnicodeError, K3LabError) as exc:
            messagebox.showerror("CSV import failed", str(exc), parent=self)

    def _export_csv(self) -> None:
        path = filedialog.asksaveasfilename(parent=self, title="Export CSV",
                                            defaultextension=".csv", filetypes=(("CSV files", "*.csv"),))
        if not path:
            return
        try:
            Path(path).write_text(export_csv(self.worksheet), encoding="utf-8", newline="")
            self.sheet_status.set(f"Exported {Path(path).name}")
        except (OSError, K3LabError) as exc:
            messagebox.showerror("CSV export failed", str(exc), parent=self)

    def _build_matrix(self, parent: ttk.Frame) -> None:
        self.matrix_page = parent
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(1, weight=1)
        ttk.Label(parent, text="EXACT K3 MATRICES · MAXIMUM 8 × 8",
                  style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))
        panes = ttk.Frame(parent, style="Page.TFrame")
        panes.grid(row=1, column=0, sticky="nsew")
        panes.columnconfigure(0, weight=1)
        panes.columnconfigure(1, weight=1)
        panes.rowconfigure(1, weight=1)
        ttk.Label(panes, text="MATRIX A · JSON", style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(panes, text="MATRIX B · JSON", style="Muted.TLabel").grid(row=0, column=1, sticky="w")
        self.matrix_a = tk.Text(panes, height=12, wrap="none")
        self.matrix_b = tk.Text(panes, height=12, wrap="none")
        self.matrix_a.grid(row=1, column=0, sticky="nsew", padx=(0, 5))
        self.matrix_b.grid(row=1, column=1, sticky="nsew", padx=(5, 0))
        self.matrix_a.insert("1.0", '[["1", "2"], ["3", "4"]]')
        self.matrix_b.insert("1.0", '[["5", "6"], ["7", "8"]]')
        controls = ttk.Frame(parent, style="Page.TFrame")
        controls.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        self.matrix_operation = tk.StringVar(value="multiply")
        ttk.Combobox(controls, textvariable=self.matrix_operation, state="readonly",
                     values=("add", "multiply", "transpose", "determinant"), width=16).pack(side="left")
        ttk.Button(controls, text="Calculate exact matrix", command=self._calculate_matrix).pack(side="left", padx=8)
        self.matrix_result = tk.Text(parent, height=7, wrap="word", state="disabled")
        self.matrix_result.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        self.matrix_status = self._status(parent, row=4)

    def _calculate_matrix(self) -> None:
        try:
            a = json.loads(self.matrix_a.get("1.0", "end"))
            b = json.loads(self.matrix_b.get("1.0", "end"))
            operation = self.matrix_operation.get()
            if operation == "add":
                result = matrix_add(a, b)
            elif operation == "multiply":
                result = matrix_multiply(a, b)
            elif operation == "transpose":
                result = matrix_transpose(a)
            else:
                result = matrix_determinant(a)
            value = json.dumps(result, ensure_ascii=False, indent=2)
            self.matrix_status.set("Exact K3 matrix operation completed")
        except (json.JSONDecodeError, K3LabError) as exc:
            value = f"ERROR: {exc}"
            self.matrix_status.set("Matrix operation rejected")
        self.matrix_result.configure(state="normal")
        self.matrix_result.delete("1.0", "end")
        self.matrix_result.insert("1.0", value)
        self.matrix_result.configure(state="disabled")

    def _build_plot(self, parent: ttk.Frame) -> None:
        self.plot_page = parent
        parent.columnconfigure(0, weight=1)
        parent.rowconfigure(2, weight=1)
        ttk.Label(parent, text="FINITE K3 SEQUENCES · EXACT SOURCE VALUES",
                  style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w")
        self.plot_source = tk.Text(parent, height=4, wrap="word")
        self.plot_source.grid(row=1, column=0, sticky="ew", pady=8)
        self.plot_source.insert("1.0", '["1", "5", "1k", "12", "3k2"]')
        self.plot_canvas = tk.Canvas(parent, height=270, highlightthickness=1,
                                     highlightbackground=self.palette.get("border", "#777"),
                                     background=self.palette.get("surface", "#FFF"))
        self.plot_canvas.grid(row=2, column=0, sticky="nsew")
        controls = ttk.Frame(parent, style="Page.TFrame")
        controls.grid(row=3, column=0, sticky="ew", pady=(8, 0))
        ttk.Button(controls, text="Plot exact sequence", command=self._draw_plot).pack(side="left")
        self.plot_status = self._status(parent, row=4)
        self._draw_plot()

    def _draw_plot(self) -> None:
        try:
            raw = json.loads(self.plot_source.get("1.0", "end"))
            points = build_plot_points(raw)
            self.plot_canvas.delete("all")
            width = max(320, self.plot_canvas.winfo_width())
            height = max(180, self.plot_canvas.winfo_height())
            margin = 36
            minimum = min(point.exact_value for point in points)
            maximum = max(point.exact_value for point in points)
            span = max(1, maximum - minimum)
            x_step = (width - 2 * margin) / max(1, len(points) - 1)
            coords = []
            for point in points:
                x = margin + point.index * x_step
                y = height - margin - ((point.exact_value - minimum) / span) * (height - 2 * margin)
                coords.extend((x, y))
            p = self.palette
            self.plot_canvas.create_line(margin, height-margin, width-margin, height-margin,
                                         fill=p.get("border", "#777"))
            if len(coords) >= 4:
                self.plot_canvas.create_line(*coords, fill=p.get("accent", "#CCA000"), width=2)
            for index, point in enumerate(points):
                x, y = coords[index * 2:index * 2 + 2]
                self.plot_canvas.create_oval(x-3, y-3, x+3, y+3, fill=p.get("accent", "#CCA000"), outline="")
            self.plot_status.set(
                f"{len(points)} exact points · min {format_k3(minimum)} · max {format_k3(maximum)}"
            )
        except (json.JSONDecodeError, K3LabError) as exc:
            self.plot_status.set(f"Plot rejected · {exc}")
            messagebox.showerror("Plot Studio", str(exc), parent=self)

    def apply_palette(self, palette: dict[str, str]) -> None:
        """Refresh the drawing canvas after the host changes its theme."""
        self.palette = dict(palette)
        if hasattr(self, "plot_canvas"):
            self.plot_canvas.configure(
                background=self.palette.get("surface", "#FFFFFF"),
                highlightbackground=self.palette.get("border", "#777"),
            )
            self._draw_plot()


__all__ = ["KaskadMathLabs"]
