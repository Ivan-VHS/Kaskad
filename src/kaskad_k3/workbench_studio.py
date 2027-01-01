"""Native Kaskad K3 research workbench.

The visual laboratory plots canonical radix-1000 coefficients returned by the
reference implementation. It does not synthesize unrelated scientific data.
"""
from __future__ import annotations

import ctypes
import json
import math
import os
import sys
from importlib.resources import files as resource_files
import tempfile
from dataclasses import dataclass
from pathlib import Path
from datetime import datetime, timezone
from tkinter import filedialog, messagebox, simpledialog, ttk
import tkinter as tk

from .concept_tk import apply_concept_tk
from .lab_views import KaskadMathLabs
from .research_ledger import ResearchLedger
from .research_store import ResearchStoreError, load_ledger, save_ledger
from .review_frontier import build_review_frontier

from kaskad_k3 import (
    RADIX,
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

_MAX_OPERAND_LENGTH = 120
_PREFERENCES_VERSION = 2
_TOKEN_FILE = Path(str(resource_files("kaskad_k3").joinpath("ivhs-color-system-v1.json")))
CLAIM_REGISTRY_RELATIVE_PATH = Path("docs") / "K3_CLAIM_REGISTRY.json"


def _discover_repository_root() -> Path | None:
    """Find a local Kaskad checkout without network access."""
    candidates = (
        Path(__file__).resolve().parents[2],
        Path.cwd(),
        Path.cwd().parent,
    )
    for candidate in candidates:
        try:
            root = candidate.resolve()
            if (root / CLAIM_REGISTRY_RELATIVE_PATH).is_file():
                return root
        except OSError:
            continue
    return None


def load_claim_registry(path: Path | None = None) -> tuple[dict[str, object], dict[str, object]]:
    """Load canonical K3 claims and a read-only review frontier.

    The review frontier validates claim IDs and dependency integrity. It is a
    planning projection only: it never changes evidence statuses or proves a claim.
    """
    registry_path = path
    if registry_path is None:
        root = _discover_repository_root()
        if root is None:
            raise FileNotFoundError(
                "Kaskad repository not found; select a checkout containing docs/K3_CLAIM_REGISTRY.json."
            )
        registry_path = root / CLAIM_REGISTRY_RELATIVE_PATH
    try:
        payload = json.loads(Path(registry_path).read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read the Kaskad claim registry: {registry_path}") from exc

    if not isinstance(payload, dict):
        raise ValueError("Kaskad claim registry root must be an object.")
    if payload.get("project") != "Kaskad" or payload.get("theory") != "Vyunenko K3":
        raise ValueError("Claim registry identity does not match Kaskad / Vyunenko K3.")
    if payload.get("schema_version") != "1.0.0" or payload.get("schema") != "schemas/k3-claim-registry.v1.schema.json":
        raise ValueError("Kaskad claim registry has an unsupported schema contract.")
    claims = payload.get("claims")
    if not isinstance(claims, list) or not claims:
        raise ValueError("Kaskad claim registry must contain a non-empty claims list.")
    for index, claim in enumerate(claims):
        if not isinstance(claim, dict):
            raise ValueError(f"Claim record {index} must be an object.")
        for key in ("id", "kind", "statement", "source", "proof_reference", "dependencies", "evidence_status"):
            if key not in claim:
                raise ValueError(f"Claim record {index} is missing {key}.")
    try:
        frontier = build_review_frontier(payload)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Kaskad claim dependency graph is invalid: {exc}") from exc
    return payload, frontier



@dataclass(frozen=True)
class K3WorkbenchResult:
    operation: str
    left_text: str
    right_text: str
    left_value: int
    right_value: int
    result_text: str
    result_value: int
    groups: tuple[int, ...]
    depth: int
    valuation: int | float
    comparison: int | None = None


def evaluate_k3_operation(left: str, right: str, operation: str) -> K3WorkbenchResult:
    """Evaluate one supported exact operation through the canonical K3 API."""
    if not isinstance(left, str) or not isinstance(right, str):
        raise TypeError("K3 operands must be text.")
    if len(left) > _MAX_OPERAND_LENGTH or len(right) > _MAX_OPERAND_LENGTH:
        raise ValueError(f"Each K3 operand is limited to {_MAX_OPERAND_LENGTH} characters.")

    left_value = parse_k3(left)
    right_value = parse_k3(right)
    if operation == "add":
        result_text = add(left, right)
    elif operation == "subtract":
        result_text = subtract(left, right)
    elif operation == "multiply":
        result_text = multiply(left, right)
    elif operation == "compare":
        relation = compare(left, right)
        difference = left_value - right_value
        result_text = {
            -1: f"{left} < {right}",
            0: f"{left} = {right}",
            1: f"{left} > {right}",
        }[relation]
        groups_value = difference
    else:
        raise ValueError(f"Unsupported K3 operation: {operation!r}")

    if operation != "compare":
        result_value = parse_k3(result_text)
        relation = None
    else:
        result_value = groups_value
    groups = tuple(to_groups(result_value))
    return K3WorkbenchResult(
        operation=operation,
        left_text=left,
        right_text=right,
        left_value=left_value,
        right_value=right_value,
        result_text=result_text,
        result_value=result_value,
        groups=groups,
        depth=k3_depth(result_value),
        valuation=valuation_1000(result_value),
        comparison=relation,
    )


def _set_windows_dpi_awareness() -> None:
    """Request per-monitor DPI awareness before Tk creates native windows."""
    if os.name != "nt":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)  # type: ignore[attr-defined]
    except (AttributeError, OSError):
        try:
            ctypes.windll.user32.SetProcessDPIAware()  # type: ignore[attr-defined]
        except (AttributeError, OSError):
            pass


def _ui_preferences_path() -> Path:
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return base / "Ivan-VHS" / "Kaskad" / "ui-preferences.json"


def _load_preferences() -> dict[str, object]:
    defaults: dict[str, object] = {
        "version": _PREFERENCES_VERSION,
        "theme": "dark",
        "font_size": 10,
        "repository_root": None,
    }
    try:
        data = json.loads(_ui_preferences_path().read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return defaults
        if data.get("theme") in {"dark", "light"}:
            defaults["theme"] = data["theme"]
        font_size = data.get("font_size")
        if isinstance(font_size, int) and not isinstance(font_size, bool) and 9 <= font_size <= 16:
            defaults["font_size"] = font_size
        repository_root = data.get("repository_root")
        if isinstance(repository_root, str) and repository_root.strip():
            defaults["repository_root"] = repository_root
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        pass
    return defaults


def _save_preferences(preferences: dict[str, object]) -> bool:
    path = _ui_preferences_path()
    temporary: Path | None = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix=".kaskad-ui-",
            suffix=".tmp",
            dir=path.parent,
            delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(preferences, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
        temporary = None
        return True
    except OSError:
        return False
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass


def _research_store_path() -> Path:
    if os.name == "nt":
        base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
    return base / "Ivan-VHS" / "Kaskad" / "research-ledger.v1.json"


def _palette_for(theme: str) -> dict[str, str]:
    fallback = {
        "dark": {
            "page": "#050505", "surface": "#141414", "surfaceRaised": "#1F1F1F",
            "surfaceActive": "#2E2E2E", "text": "#FFFFFF", "textSecondary": "#E4E4E4",
            "textMuted": "#B8B8B8", "border": "#3A3A3A", "accent": "#FFD600",
            "accentHover": "#FFE66E", "selection": "#514400", "input": "#141414",
        },
        "light": {
            "page": "#F6F5F2", "surface": "#FFFFFF", "surfaceRaised": "#EEEDE9",
            "surfaceActive": "#F4E28A", "text": "#080808", "textSecondary": "#303030",
            "textMuted": "#555555", "border": "#D0CFCA", "accent": "#D6A900",
            "accentHover": "#F0C900", "selection": "#F4E28A", "input": "#FFFFFF",
        },
    }
    try:
        tokens = json.loads(_TOKEN_FILE.read_text(encoding="utf-8"))
        semantic = tokens["semantic"][theme]
        required = set(fallback[theme])
        if required.issubset(semantic):
            return {key: str(semantic[key]) for key in required}
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        pass
    return fallback[theme]


class KaskadWorkbench(tk.Tk):
    """Three-pane desktop workbench for exact finite K3 operations."""

    def __init__(self) -> None:
        _set_windows_dpi_awareness()
        super().__init__()
        self.title("Kaskad · K3 Research Workbench")
        self.minsize(1120, 630)

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        target_width = min(int(screen_width * 0.94), int(screen_height * 0.90 * 16 / 9))
        target_width = max(1120, target_width)
        target_height = round(target_width * 9 / 16)
        left = max(0, (screen_width - target_width) // 2)
        top = max(0, (screen_height - target_height) // 2)
        self.geometry(f"{target_width}x{target_height}+{left}+{top}")
        try:
            self.aspect(16, 9, 16, 9)
        except tk.TclError:
            pass
        try:
            dpi = float(self.winfo_fpixels("1i"))
            self.tk.call("tk", "scaling", max(1.0, dpi / 72.0))
        except (tk.TclError, ValueError):
            pass

        self._preferences = _load_preferences()
        saved_root = self._preferences.get("repository_root")
        if isinstance(saved_root, str) and saved_root.strip():
            candidate_root = Path(saved_root).expanduser()
            self.repository_root = candidate_root.resolve() if candidate_root.is_dir() else _discover_repository_root()
        else:
            self.repository_root = _discover_repository_root()
        self.claim_registry: dict[str, object] = {}
        self.claim_frontier: dict[str, object] = {}
        self.claim_registry_error: str | None = None
        self._reload_claim_registry()
        self._theme_mode = str(self._preferences["theme"])
        self._font_size = int(self._preferences["font_size"])
        self._palette = _palette_for(self._theme_mode)
        self.left_value = tk.StringVar(value="1k1")
        self.right_value = tk.StringVar(value="999")
        self.operation = tk.StringVar(value="add")
        self.result_text = tk.StringVar(value="Введите два канонических числа K3 и выполните операцию.")
        self.status_text = tk.StringVar(value="Готово · точная конечная арифметика · локальная сессия")
        self.last_result: K3WorkbenchResult | None = None
        self.history: list[K3WorkbenchResult] = []
        self.research_store_path = _research_store_path()
        self.research_load_error: str | None = None
        try:
            self.research_ledger = load_ledger(self.research_store_path)
        except ResearchStoreError as exc:
            # Keep a corrupt snapshot untouched; never silently overwrite evidence.
            self.research_ledger = ResearchLedger()
            self.research_load_error = str(exc)
        self.research_summary = tk.StringVar(value="Loading research ledger…")
        self.research_selection: str | None = None

        self._build()
        self.bind("<Control-Return>", self._calculate_shortcut)
        self.bind("<Control-l>", self._clear_shortcut)
        self.bind("<Control-Shift-c>", self._copy_shortcut)
        self.bind("<Escape>", self._escape_shortcut)
        self.protocol("WM_DELETE_WINDOW", self._close)

    def _apply_theme(self) -> None:
        p = self._palette
        self.configure(background=p["page"])
        self.option_add("*Font", ("Segoe UI", self._font_size))
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(".", background=p["surface"], foreground=p["text"], font=("Segoe UI", self._font_size))
        style.configure("TFrame", background=p["page"])
        style.configure("Panel.TFrame", background=p["surface"], relief="flat", borderwidth=1)
        style.configure("Raised.TFrame", background=p["surfaceRaised"])
        style.configure("Page.TFrame", background=p["page"])
        style.configure("TLabel", background=p["surface"], foreground=p["text"])
        style.configure("Page.TLabel", background=p["page"], foreground=p["text"])
        style.configure("Muted.TLabel", background=p["surface"], foreground=p["textMuted"])
        style.configure("Eyebrow.TLabel", background=p["surface"], foreground=p["accent"],
                        font=("Segoe UI", max(8, self._font_size - 1), "bold"))
        style.configure("Hero.TLabel", background=p["page"], foreground=p["text"],
                        font=("Segoe UI Semibold", self._font_size + 12))
        style.configure("PanelTitle.TLabel", background=p["surface"], foreground=p["text"],
                        font=("Segoe UI Semibold", self._font_size + 1))
        style.configure("Result.TLabel", background=p["surfaceRaised"], foreground=p["accent"],
                        font=("Cascadia Mono", self._font_size + 8, "bold"))
        style.configure("TButton", background=p["surfaceRaised"], foreground=p["text"],
                        bordercolor=p["border"], padding=(13, 9), focusthickness=2, focuscolor=p["accent"])
        style.map("TButton",
                  background=[("disabled", p["surface"]), ("pressed", p["accentHover"]), ("active", p["surfaceActive"])],
                  foreground=[("disabled", p["textMuted"]), ("active", p["text"])])
        style.configure("Accent.TButton", background=p["accent"], foreground="#080808",
                        bordercolor=p["accent"], font=("Segoe UI Semibold", self._font_size), padding=(15, 10))
        style.map("Accent.TButton", background=[("pressed", p["accentHover"]), ("active", p["accentHover"])],
                  foreground=[("disabled", p["textMuted"])])
        style.configure("TEntry", fieldbackground=p["input"], foreground=p["text"],
                        insertcolor=p["accent"], bordercolor=p["border"], padding=(11, 9))
        style.configure("TCombobox", fieldbackground=p["input"], background=p["surfaceRaised"],
                        foreground=p["text"], arrowcolor=p["accent"], padding=(10, 8))
        style.map("TCombobox", fieldbackground=[("readonly", p["input"])],
                  foreground=[("readonly", p["text"])])
        style.configure("Treeview", background=p["surface"], fieldbackground=p["surface"],
                        foreground=p["text"], bordercolor=p["border"], rowheight=30,
                        font=("Cascadia Mono", max(9, self._font_size - 1)))
        style.configure("Treeview.Heading", background=p["surfaceRaised"], foreground=p["textSecondary"],
                        relief="flat", padding=(9, 8), font=("Segoe UI Semibold", max(8, self._font_size - 1)))
        style.map("Treeview", background=[("selected", p["selection"])],
                  foreground=[("selected", p["accent"])])
        style.configure("TScrollbar", background=p["surfaceRaised"], troughcolor=p["surface"])
        style.configure("TSeparator", background=p["border"])
        apply_concept_tk(self, style, "chronos")

    def _build(self) -> None:
        self._palette = _palette_for(self._theme_mode)
        self._apply_theme()
        p = self._palette

        page = ttk.Frame(self, style="Page.TFrame", padding=(22, 18, 22, 14))
        page.pack(fill="both", expand=True)
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)

        header = ttk.Frame(page, style="Page.TFrame")
        header.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        header.columnconfigure(0, weight=1)
        title_stack = ttk.Frame(header, style="Page.TFrame")
        title_stack.grid(row=0, column=0, sticky="w")
        ttk.Label(title_stack, text="KASKAD", style="Hero.TLabel").pack(anchor="w")
        ttk.Label(title_stack, text="K3 RESEARCH  /  EXACT FINITE ARITHMETIC",
                  style="Eyebrow.TLabel").pack(anchor="w", pady=(2, 0))
        header_actions = ttk.Frame(header, style="Page.TFrame")
        header_actions.grid(row=0, column=1, sticky="e")
        ttk.Label(header_actions, text="RADIX 1000  ·  EXACT INTEGER MODEL",
                  style="Eyebrow.TLabel").pack(side="left", padx=(0, 14))
        theme_label = "Светлая тема" if self._theme_mode == "dark" else "Тёмная тема"
        ttk.Button(header_actions, text=theme_label, command=self._toggle_theme).pack(side="left")

        self.workspace_tabs = ttk.Notebook(page)
        self.workspace_tabs.grid(row=1, column=0, sticky="nsew")
        arithmetic_page = ttk.Frame(self.workspace_tabs, style="Page.TFrame", padding=(0, 8, 0, 0))
        research_page = ttk.Frame(self.workspace_tabs, style="Page.TFrame", padding=(0, 8, 0, 0))
        claim_page = ttk.Frame(self.workspace_tabs, style="Page.TFrame", padding=(0, 8, 0, 0))
        self.workspace_tabs.add(arithmetic_page, text="Arithmetic")
        self.workspace_tabs.add(research_page, text="Research Ledger")
        self.workspace_tabs.add(claim_page, text="Claim Registry")
        workspace = ttk.Frame(arithmetic_page, style="Page.TFrame")
        workspace.pack(fill="both", expand=True)
        workspace.columnconfigure(0, weight=3, minsize=270)
        workspace.columnconfigure(1, weight=6, minsize=420)
        workspace.columnconfigure(2, weight=3, minsize=245)
        workspace.rowconfigure(0, weight=1)

        inputs = ttk.Frame(workspace, style="CV.Glass.TFrame", padding=17)
        inputs.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        ttk.Label(inputs, text="CALCULATION INPUT", style="Eyebrow.TLabel").pack(anchor="w")
        ttk.Label(inputs, text="Точная операция K3", style="PanelTitle.TLabel").pack(anchor="w", pady=(4, 6))
        ttk.Label(inputs, text="Используйте каноническую запись. Разделитель k отделяет группы основания 1000.",
                  style="Muted.TLabel", wraplength=290).pack(anchor="w", pady=(0, 16))

        ttk.Label(inputs, text="ЛЕВЫЙ ОПЕРАНД", style="Eyebrow.TLabel").pack(anchor="w")
        self.left_entry = ttk.Entry(inputs, textvariable=self.left_value)
        self.left_entry.pack(fill="x", pady=(5, 13))
        ttk.Label(inputs, text="ПРАВЫЙ ОПЕРАНД", style="Eyebrow.TLabel").pack(anchor="w")
        self.right_entry = ttk.Entry(inputs, textvariable=self.right_value)
        self.right_entry.pack(fill="x", pady=(5, 13))
        ttk.Label(inputs, text="ОПЕРАЦИЯ", style="Eyebrow.TLabel").pack(anchor="w")
        self.operation_box = ttk.Combobox(
            inputs, textvariable=self.operation, state="readonly",
            values=("add", "subtract", "multiply", "compare"),
        )
        self.operation_box.pack(fill="x", pady=(5, 15))
        ttk.Button(inputs, text="Вычислить точно", style="Accent.TButton",
                   command=self.calculate).pack(fill="x")
        action_row = ttk.Frame(inputs, style="Panel.TFrame")
        action_row.pack(fill="x", pady=(8, 0))
        ttk.Button(action_row, text="Очистить", command=self.clear_inputs).pack(side="left", fill="x", expand=True)
        ttk.Button(action_row, text="Пример", command=self.load_example).pack(side="left", fill="x", expand=True, padx=(7, 0))
        ttk.Separator(inputs).pack(fill="x", pady=18)
        ttk.Label(inputs, text="УПРАВЛЕНИЕ", style="Eyebrow.TLabel").pack(anchor="w")
        ttk.Label(inputs, text="Ctrl + Enter  ·  вычислить\nCtrl + L  ·  очистить ввод\nCtrl + Shift + C  ·  копировать результат",
                  style="Muted.TLabel", justify="left").pack(anchor="w", pady=(6, 0))
        ttk.Label(inputs, text="Вычислительная проверка не является математическим доказательством.",
                  style="Muted.TLabel", wraplength=290).pack(anchor="w", side="bottom", pady=(12, 0))

        center = ttk.Frame(workspace, style="CV.Glass.TFrame", padding=16)
        center.grid(row=0, column=1, sticky="nsew", padx=(0, 10))
        center.columnconfigure(0, weight=1)
        center.rowconfigure(3, weight=1)
        result_header = ttk.Frame(center, style="Panel.TFrame")
        result_header.grid(row=0, column=0, sticky="ew", pady=(0, 9))
        ttk.Label(result_header, text="RESULT INSPECTOR", style="Eyebrow.TLabel").pack(side="left")
        ttk.Label(result_header, text="EXACT RESULT  /  GROUP PROFILE",
                  style="Muted.TLabel").pack(side="right")
        result_card = ttk.Frame(center, style="CV.PageHero.TFrame", padding=(14, 12))
        result_card.grid(row=1, column=0, sticky="ew", pady=(0, 12))
        ttk.Label(result_card, textvariable=self.result_text, style="Result.TLabel",
                  wraplength=820).pack(anchor="w", fill="x")
        self.result_note = ttk.Label(result_card, text="Группы будут показаны после вычисления.",
                                     style="Muted.TLabel")
        self.result_note.pack(anchor="w", pady=(5, 0))

        chart_header = ttk.Frame(center, style="Panel.TFrame")
        chart_header.grid(row=2, column=0, sticky="ew", pady=(0, 6))
        ttk.Label(chart_header, text="K3 COEFFICIENT MAP", style="Eyebrow.TLabel").pack(side="left")
        ttk.Label(chart_header, text="LSG ←  ·  коэффициенты 0–999",
                  style="Muted.TLabel").pack(side="right")
        chart_frame = ttk.Frame(center, style="CV.Recessed.TFrame")
        chart_frame.grid(row=3, column=0, sticky="nsew")
        chart_frame.columnconfigure(0, weight=1)
        chart_frame.rowconfigure(0, weight=1)
        self.group_canvas = tk.Canvas(chart_frame, height=205, highlightthickness=0,
                                      background=p["surface"])
        self.group_canvas.grid(row=0, column=0, sticky="nsew")
        chart_xscroll = ttk.Scrollbar(chart_frame, orient="horizontal", command=self.group_canvas.xview)
        chart_xscroll.grid(row=1, column=0, sticky="ew")
        self.group_canvas.configure(xscrollcommand=chart_xscroll.set)
        self.group_canvas.bind("<Configure>", lambda _event: self._draw_group_chart())

        table_header = ttk.Frame(center, style="Panel.TFrame")
        table_header.grid(row=4, column=0, sticky="ew", pady=(12, 5))
        ttk.Label(table_header, text="POSITIONAL DECOMPOSITION", style="Eyebrow.TLabel").pack(side="left")
        self.group_count_label = ttk.Label(table_header, text="0 групп", style="Muted.TLabel")
        self.group_count_label.pack(side="right")
        table_frame = ttk.Frame(center, style="Panel.TFrame")
        table_frame.grid(row=5, column=0, sticky="ew")
        table_frame.columnconfigure(0, weight=1)
        self.group_table = ttk.Treeview(
            table_frame, columns=("position", "coefficient", "contribution"),
            show="headings", height=5,
        )
        self.group_table.heading("position", text="ПОЗИЦИЯ")
        self.group_table.heading("coefficient", text="КОЭФФИЦИЕНТ")
        self.group_table.heading("contribution", text="ВКЛАД В ЧИСЛО")
        self.group_table.column("position", width=82, anchor="center", stretch=False)
        self.group_table.column("coefficient", width=90, anchor="e", stretch=False)
        self.group_table.column("contribution", width=180, anchor="e", stretch=True)
        self.group_table.grid(row=0, column=0, sticky="ew")
        table_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.group_table.yview)
        table_scroll.grid(row=0, column=1, sticky="ns")
        self.group_table.configure(yscrollcommand=table_scroll.set)

        inspector = ttk.Frame(workspace, style="CV.Glass.TFrame", padding=15)
        inspector.grid(row=0, column=2, sticky="nsew")
        ttk.Label(inspector, text="VARIABLE & PARAMETER INSPECTOR",
                  style="Eyebrow.TLabel", wraplength=220).pack(anchor="w")
        ttk.Label(inspector, text="Свойства числа", style="PanelTitle.TLabel").pack(anchor="w", pady=(4, 13))
        self.metric_vars: dict[str, tk.StringVar] = {}
        for key, caption in (
            ("radix", "Основание системы"),
            ("depth", "Глубина записи"),
            ("valuation", "Нулевые группы справа"),
            ("sign", "Знак результата"),
        ):
            block = ttk.Frame(inspector, style="Raised.TFrame", padding=(10, 8))
            block.pack(fill="x", pady=(0, 7))
            ttk.Label(block, text=caption.upper(), style="Eyebrow.TLabel").pack(anchor="w")
            variable = tk.StringVar(value="—")
            self.metric_vars[key] = variable
            ttk.Label(block, textvariable=variable, style="PanelTitle.TLabel").pack(anchor="w", pady=(3, 0))

        ttk.Separator(inspector).pack(fill="x", pady=12)
        ttk.Label(inspector, text="SESSION HISTORY", style="Eyebrow.TLabel").pack(anchor="w")
        history_frame = ttk.Frame(inspector, style="CV.Recessed.TFrame")
        history_frame.pack(fill="both", expand=True, pady=(7, 0))
        self.history_list = tk.Listbox(
            history_frame, height=7, activestyle="none",
            background=p["surfaceRaised"], foreground=p["text"],
            selectbackground=p["selection"], selectforeground=p["text"],
            highlightthickness=1, highlightbackground=p["border"],
            relief="flat", borderwidth=0, font=("Cascadia Mono", max(8, self._font_size - 2)),
        )
        self.history_list.pack(fill="both", expand=True)
        self.history_list.bind("<<ListboxSelect>>", self._restore_history)
        ttk.Button(inspector, text="Копировать результат", command=self.copy_result).pack(fill="x", pady=(9, 0))

        footer = ttk.Frame(page, style="Page.TFrame")
        footer.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        ttk.Label(footer, text="KASKAD  ·  K3 FINITE MODEL  ·  CANONICAL API",
                  style="Eyebrow.TLabel").pack(side="left")
        ttk.Label(footer, textvariable=self.status_text, style="Muted.TLabel").pack(side="right")

        self._build_research_page(research_page)
        self._build_claim_page(claim_page)
        self._refresh_research_view()
        self._refresh_history()
        self._draw_group_chart()
        if self.last_result is not None:
            self._render_result(self.last_result)

    def _build_research_page(self, parent: ttk.Frame) -> None:
        p = self._palette
        parent.columnconfigure(0, weight=3)
        parent.columnconfigure(1, weight=4)
        parent.rowconfigure(1, weight=1)

        header = ttk.Frame(parent, style="Page.TFrame")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 10))
        ttk.Label(header, text="PROVENANCE-AWARE RESEARCH",
                  style="Eyebrow.TLabel").pack(side="left")
        ttk.Label(header, textvariable=self.research_summary,
                  style="Muted.TLabel").pack(side="right")

        registry = ttk.Frame(parent, style="Panel.TFrame", padding=12)
        registry.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        registry.columnconfigure(0, weight=1)
        registry.rowconfigure(1, weight=1)
        ttk.Label(registry, text="HYPOTHESIS & EVIDENCE LEDGER",
                  style="PanelTitle.TLabel").grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.research_table = ttk.Treeview(
            registry, columns=("status", "evidence", "revision"), show="tree headings",
            selectmode="browse",
        )
        self.research_table.heading("#0", text="HYPOTHESIS")
        self.research_table.heading("status", text="STATUS")
        self.research_table.heading("evidence", text="EVIDENCE")
        self.research_table.heading("revision", text="REV.")
        self.research_table.column("#0", width=180, minwidth=120)
        self.research_table.column("status", width=105, anchor="center", stretch=False)
        self.research_table.column("evidence", width=85, anchor="center", stretch=False)
        self.research_table.column("revision", width=55, anchor="center", stretch=False)
        self.research_table.grid(row=1, column=0, sticky="nsew")
        table_scroll = ttk.Scrollbar(registry, orient="vertical", command=self.research_table.yview)
        table_scroll.grid(row=1, column=1, sticky="ns")
        self.research_table.configure(yscrollcommand=table_scroll.set)
        self.research_table.bind("<<TreeviewSelect>>", self._show_research_selection)

        action_grid = ttk.Frame(registry, style="Panel.TFrame")
        action_grid.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        for column in range(2):
            action_grid.columnconfigure(column, weight=1)
        actions = (
            ("＋ Hypothesis", self._add_hypothesis),
            ("＋ Evidence", self._add_evidence),
            ("Review status", self._review_hypothesis),
            ("Sample assessment", self._add_sample_assessment),
            ("Verify chain", self._verify_research_chain),
            ("Save ledger", self._save_research_ledger),
        )
        for index, (label, command) in enumerate(actions):
            ttk.Button(action_grid, text=label, command=command).grid(
                row=index // 2, column=index % 2, sticky="ew", padx=3, pady=3
            )

        inspector = ttk.Frame(parent, style="Panel.TFrame", padding=12)
        inspector.grid(row=1, column=1, sticky="nsew", padx=(8, 0))
        inspector.columnconfigure(0, weight=1)
        inspector.rowconfigure(1, weight=1)
        ttk.Label(inspector, text="SELECTED RECORD", style="Eyebrow.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 6))
        self.research_detail = tk.Text(
            inspector, height=12, wrap="word", relief="flat", borderwidth=0,
            background=p["surfaceRaised"], foreground=p["text"],
            insertbackground=p["accent"], padx=10, pady=9,
            font=("Cascadia Mono", max(8, self._font_size - 1)),
        )
        self.research_detail.grid(row=1, column=0, sticky="nsew")
        self.research_detail.configure(state="disabled")
        ttk.Label(inspector, text="HASH-CHAIN EVENT LOG", style="Eyebrow.TLabel").grid(
            row=2, column=0, sticky="w", pady=(12, 6))
        self.research_events = ttk.Treeview(
            inspector, columns=("event", "digest"), show="headings", height=7)
        self.research_events.heading("event", text="EVENT")
        self.research_events.heading("digest", text="EVENT SHA-256")
        self.research_events.column("event", width=190, minwidth=120)
        self.research_events.column("digest", width=290, minwidth=160)
        self.research_events.grid(row=3, column=0, sticky="ew")
        ttk.Label(
            inspector,
            text=("Evidence never automatically changes a hypothesis status. "
                  "A finite computation is not a proof."),
            style="Muted.TLabel", wraplength=520, justify="left",
        ).grid(row=4, column=0, sticky="ew", pady=(9, 0))


    def _reload_claim_registry(self) -> None:
        self.claim_registry_error = None
        self.claim_registry = {}
        self.claim_frontier = {}
        if self.repository_root is None:
            self.claim_registry_error = (
                "Kaskad repository checkout was not found. Select a local checkout containing docs/K3_CLAIM_REGISTRY.json."
            )
            return
        registry_path = self.repository_root / CLAIM_REGISTRY_RELATIVE_PATH
        try:
            self.claim_registry, self.claim_frontier = load_claim_registry(registry_path)
        except (OSError, ValueError, TypeError) as exc:
            self.claim_registry_error = str(exc)

    def _choose_repository(self) -> None:
        initial = str(self.repository_root) if self.repository_root else str(Path.home())
        selected = filedialog.askdirectory(
            title="Choose the Kaskad repository checkout",
            initialdir=initial,
            parent=self,
        )
        if not selected:
            return
        root = Path(selected).expanduser().resolve()
        registry_path = root / CLAIM_REGISTRY_RELATIVE_PATH
        if not registry_path.is_file():
            messagebox.showerror(
                "Kaskad repository",
                f"The selected folder does not contain {CLAIM_REGISTRY_RELATIVE_PATH.as_posix()}.",
                parent=self,
            )
            return
        try:
            registry, frontier = load_claim_registry(registry_path)
        except (OSError, ValueError, TypeError) as exc:
            messagebox.showerror("Kaskad claim registry", str(exc), parent=self)
            return
        self.repository_root = root
        self.claim_registry = registry
        self.claim_frontier = frontier
        self.claim_registry_error = None
        self._preferences["repository_root"] = str(root)
        _save_preferences(self._preferences)
        self._refresh_claim_registry()
        self.status_text.set("Kaskad repository connected · canonical claims loaded")

    def _build_claim_page(self, parent: ttk.Frame) -> None:
        parent.columnconfigure(0, weight=3)
        parent.columnconfigure(1, weight=5)
        parent.rowconfigure(2, weight=1)

        header = ttk.Frame(parent, style="Page.TFrame")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 9))
        ttk.Label(header, text="CANONICAL K3 CLAIM REGISTRY",
                  style="Eyebrow.TLabel").pack(side="left")
        ttk.Button(header, text="Select repository…", command=self._choose_repository).pack(side="right")

        self.claim_registry_summary = tk.StringVar(value="Loading canonical registry…")
        ttk.Label(parent, textvariable=self.claim_registry_summary,
                  style="Muted.TLabel").grid(row=1, column=0, columnspan=2, sticky="w", pady=(0, 8))

        registry = ttk.Frame(parent, style="Panel.TFrame", padding=10)
        registry.grid(row=2, column=0, sticky="nsew", padx=(0, 8))
        registry.columnconfigure(0, weight=1)
        registry.rowconfigure(2, weight=1)

        filters = ttk.Frame(registry, style="Panel.TFrame")
        filters.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        filters.columnconfigure(0, weight=1)
        self.claim_query = tk.StringVar()
        self.claim_kind = tk.StringVar(value="All kinds")
        self.claim_search_entry = ttk.Entry(filters, textvariable=self.claim_query)
        self.claim_search_entry.grid(row=0, column=0, sticky="ew", padx=(0, 7))
        self.claim_search_entry.bind("<Return>", lambda _event: self._refresh_claim_registry())
        self.claim_kind_box = ttk.Combobox(
            filters, textvariable=self.claim_kind, state="readonly", width=19,
        )
        self.claim_kind_box.grid(row=0, column=1, sticky="ew")
        self.claim_kind_box.bind("<<ComboboxSelected>>", lambda _event: self._refresh_claim_registry())
        ttk.Button(registry, text="Filter claims", command=self._refresh_claim_registry).grid(
            row=1, column=0, sticky="ew", pady=(0, 7))

        self.claim_table = ttk.Treeview(
            registry, columns=("kind", "status"), show="tree headings", selectmode="browse",
        )
        self.claim_table.heading("#0", text="CLAIM ID")
        self.claim_table.heading("kind", text="KIND")
        self.claim_table.heading("status", text="EVIDENCE STATUS")
        self.claim_table.column("#0", width=135, minwidth=100, stretch=False)
        self.claim_table.column("kind", width=115, minwidth=90, stretch=False)
        self.claim_table.column("status", width=245, minwidth=150)
        self.claim_table.grid(row=2, column=0, sticky="nsew")
        claim_scroll = ttk.Scrollbar(registry, orient="vertical", command=self.claim_table.yview)
        claim_scroll.grid(row=2, column=1, sticky="ns")
        self.claim_table.configure(yscrollcommand=claim_scroll.set)
        self.claim_table.bind("<<TreeviewSelect>>", self._show_claim_selection)

        inspector = ttk.Frame(parent, style="Panel.TFrame", padding=12)
        inspector.grid(row=2, column=1, sticky="nsew", padx=(8, 0))
        inspector.columnconfigure(0, weight=1)
        inspector.rowconfigure(2, weight=1)
        ttk.Label(inspector, text="CLAIM INSPECTOR", style="Eyebrow.TLabel").grid(
            row=0, column=0, sticky="w")
        self.claim_title = tk.StringVar(value="Select a claim")
        ttk.Label(inspector, textvariable=self.claim_title, style="PanelTitle.TLabel",
                  wraplength=650).grid(row=1, column=0, sticky="ew", pady=(5, 8))
        self.claim_detail = tk.Text(
            inspector, wrap="word", relief="flat", borderwidth=0,
            background=self._palette["surfaceRaised"], foreground=self._palette["text"],
            insertbackground=self._palette["accent"], padx=12, pady=10,
            font=("Segoe UI", max(9, self._font_size)),
        )
        self.claim_detail.grid(row=2, column=0, sticky="nsew")
        claim_detail_scroll = ttk.Scrollbar(inspector, orient="vertical", command=self.claim_detail.yview)
        claim_detail_scroll.grid(row=2, column=1, sticky="ns")
        self.claim_detail.configure(yscrollcommand=claim_detail_scroll.set, state="disabled")
        self.claim_source_button = ttk.Button(
            inspector, text="Open canonical source", command=self._open_claim_source,
        )
        self.claim_source_button.grid(row=3, column=0, sticky="w", pady=(9, 0))
        self.selected_claim_id: str | None = None
        self._refresh_claim_registry()

    def _refresh_claim_registry(self) -> None:
        if not hasattr(self, "claim_table"):
            return
        for item in self.claim_table.get_children():
            self.claim_table.delete(item)
        registry_claims = self.claim_registry.get("claims", [])
        if self.claim_registry_error or not isinstance(registry_claims, list):
            self.claim_kind_box.configure(values=("All kinds",))
            self.claim_kind.set("All kinds")
            self.claim_registry_summary.set(
                "Registry unavailable · " + (self.claim_registry_error or "Invalid registry data.")
            )
            self.claim_title.set("Kaskad checkout not connected")
            self._set_claim_detail(
                self.claim_registry_error or
                "Select a local Kaskad checkout to inspect its canonical claim registry."
            )
            self.selected_claim_id = None
            return

        kinds = sorted({str(claim.get("kind", "")) for claim in registry_claims if claim.get("kind")})
        kind_values = ["All kinds", *kinds]
        self.claim_kind_box.configure(values=kind_values)
        if self.claim_kind.get() not in kind_values:
            self.claim_kind.set("All kinds")

        query = self.claim_query.get().strip().casefold()
        selected_kind = self.claim_kind.get()
        for claim in registry_claims:
            kind = str(claim.get("kind", ""))
            if selected_kind != "All kinds" and kind != selected_kind:
                continue
            searchable = " ".join(str(claim.get(key, "")) for key in (
                "id", "kind", "statement", "source", "proof_reference",
                "evidence_status", "independent_review", "dependencies",
            )).casefold()
            if query and query not in searchable:
                continue
            claim_id = str(claim["id"])
            self.claim_table.insert(
                "", "end", iid=claim_id, text=claim_id,
                values=(kind, claim.get("evidence_status", "unknown")),
            )

        frontier = self.claim_frontier
        ready = len(frontier.get("frontier", [])) if isinstance(frontier, dict) else 0
        blocked = len(frontier.get("blocked", [])) if isinstance(frontier, dict) else 0
        self.claim_registry_summary.set(
            f"{len(registry_claims)} canonical claims · {ready} review-ready · "
            f"{blocked} dependency-blocked · read-only source projection"
        )

    def _show_claim_selection(self, _event: object = None) -> None:
        selection = self.claim_table.selection()
        if not selection:
            return
        claim_id = selection[0]
        claims = self.claim_registry.get("claims", [])
        claim = next((item for item in claims if item.get("id") == claim_id), None)
        if claim is None:
            return
        self.selected_claim_id = claim_id
        self.claim_title.set(f"{claim_id} · {claim.get('kind', 'claim')}")
        scope = claim.get("scope")
        lines = [
            f"ID: {claim_id}",
            f"Kind: {claim.get('kind', 'not specified')}",
            f"Evidence status: {claim.get('evidence_status', 'not specified')}",
            f"Independent review: {claim.get('independent_review', 'not recorded')}",
            "",
            "STATEMENT",
            str(claim.get("statement", "")),
            "",
            "SOURCE",
            str(claim.get("source", "")),
            "",
            "PROOF / REFERENCE",
            str(claim.get("proof_reference", "")),
            "",
            "DEPENDENCIES",
            ", ".join(claim.get("dependencies", [])) or "None recorded",
        ]
        if isinstance(scope, dict):
            lines.extend(("", "SCOPE"))
            lines.append(f"Domain: {scope.get('domain', '')}")
            lines.append("Assumptions:")
            lines.extend(f"  • {item}" for item in scope.get("assumptions", []))
            lines.append(f"Boundary: {scope.get('boundary', '')}")
        for key in ("machine_check_scope", "classical_context", "verification_note", "witness"):
            if claim.get(key):
                lines.extend(("", key.replace("_", " ").upper(), str(claim[key])))
        lines.extend((
            "",
            "EPISTEMIC BOUNDARY",
            "This view reproduces the registry status. Finite computation, UI display and CI checks do not prove a general theorem or upgrade its status.",
        ))
        self._set_claim_detail("\n".join(lines))

    def _set_claim_detail(self, value: str) -> None:
        if not hasattr(self, "claim_detail"):
            return
        self.claim_detail.configure(state="normal")
        self.claim_detail.delete("1.0", "end")
        self.claim_detail.insert("1.0", value)
        self.claim_detail.configure(state="disabled")

    def _open_claim_source(self) -> None:
        if not self.selected_claim_id or self.repository_root is None:
            return
        claims = self.claim_registry.get("claims", [])
        claim = next((item for item in claims if item.get("id") == self.selected_claim_id), None)
        if claim is None:
            return
        source_ref = claim.get("source")
        if not isinstance(source_ref, str) or not source_ref.strip():
            messagebox.showinfo("Claim source", "This claim has no source path recorded.", parent=self)
            return
        root = self.repository_root.resolve()
        candidate = (root / source_ref).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            messagebox.showerror("Claim source", "The source path escapes the selected Kaskad checkout.", parent=self)
            return
        if not candidate.is_file() or candidate.suffix.lower() not in {".md", ".txt", ".json", ".tex", ".bib", ".csv"}:
            messagebox.showerror("Claim source", f"Source file is missing or unsupported: {source_ref}", parent=self)
            return
        try:
            content = candidate.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            messagebox.showerror("Claim source", f"Cannot read {source_ref}: {exc}", parent=self)
            return

        dialog = tk.Toplevel(self)
        dialog.title(f"Kaskad source · {source_ref}")
        dialog.geometry("960x720")
        dialog.transient(self)
        dialog.columnconfigure(0, weight=1)
        dialog.rowconfigure(1, weight=1)
        ttk.Label(dialog, text=source_ref, padding=10).grid(row=0, column=0, sticky="ew")
        viewer = tk.Text(
            dialog, wrap="word", relief="flat", borderwidth=0,
            background=self._palette["surface"], foreground=self._palette["text"],
            padx=16, pady=14, font=("Cascadia Mono", max(9, self._font_size - 1)),
        )
        viewer.grid(row=1, column=0, sticky="nsew")
        viewer.insert("1.0", content)
        viewer.configure(state="disabled")
        scroll = ttk.Scrollbar(dialog, orient="vertical", command=viewer.yview)
        scroll.grid(row=1, column=1, sticky="ns")
        viewer.configure(yscrollcommand=scroll.set)
        ttk.Button(dialog, text="Close", command=dialog.destroy).grid(
            row=2, column=0, sticky="e", padx=10, pady=10)
        dialog.grab_set()

    def _research_form(self, title: str, fields: tuple[tuple[str, str], ...],
                       multiline: tuple[str, ...] = ()) -> dict[str, str] | None:
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.transient(self)
        dialog.resizable(True, True)
        dialog.configure(background=self._palette["page"])
        dialog.columnconfigure(1, weight=1)
        variables: dict[str, tk.StringVar] = {}
        text_widgets: dict[str, tk.Text] = {}
        for row, (key, label) in enumerate(fields):
            ttk.Label(dialog, text=label).grid(row=row, column=0, sticky="nw", padx=12, pady=7)
            if key in multiline:
                widget = tk.Text(
                    dialog, height=4, width=58, wrap="word",
                    background=self._palette["input"], foreground=self._palette["text"],
                    insertbackground=self._palette["accent"],
                )
                widget.grid(row=row, column=1, sticky="ew", padx=(0, 12), pady=7)
                text_widgets[key] = widget
            else:
                variable = tk.StringVar()
                variables[key] = variable
                ttk.Entry(dialog, textvariable=variable, width=58).grid(
                    row=row, column=1, sticky="ew", padx=(0, 12), pady=7)
        result: dict[str, str] = {}

        def accept() -> None:
            result.update({key: value.get().strip() for key, value in variables.items()})
            result.update({key: widget.get("1.0", "end").strip()
                           for key, widget in text_widgets.items()})
            missing = [key for key, value in result.items() if not value]
            if missing:
                messagebox.showerror("Required fields", "Fill in all fields.", parent=dialog)
                return
            dialog.destroy()

        buttons = ttk.Frame(dialog)
        buttons.grid(row=len(fields), column=0, columnspan=2, sticky="e", padx=12, pady=12)
        ttk.Button(buttons, text="Cancel", command=dialog.destroy).pack(side="right")
        ttk.Button(buttons, text="Save", style="Accent.TButton", command=accept).pack(
            side="right", padx=(0, 8))
        dialog.grab_set()
        dialog.wait_window()
        return result or None

    def _selected_hypothesis(self):
        selection = self.research_table.selection()
        if not selection:
            messagebox.showinfo("Research ledger", "Select a hypothesis first.", parent=self)
            return None
        hypothesis_id = selection[0]
        hypothesis = self.research_ledger.hypotheses.get(hypothesis_id)
        if hypothesis is None:
            return None
        return hypothesis

    def _add_hypothesis(self) -> None:
        if self.research_load_error:
            messagebox.showerror("Research ledger is read-only",
                                 "The stored ledger failed validation. Preserve and repair it before adding records.",
                                 parent=self)
            return
        fields = self._research_form(
            "New hypothesis",
            (("hypothesis_id", "Stable ID"), ("statement", "Statement"),
             ("scope", "Scope / assumptions")),
            multiline=("statement", "scope"),
        )
        if not fields:
            return
        try:
            now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
            self.research_ledger.add_hypothesis(
                fields["hypothesis_id"], fields["statement"], fields["scope"],
                created_at_utc=now,
            )
            self._persist_research_mutation()
            self._refresh_research_view(fields["hypothesis_id"])
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Hypothesis rejected", str(exc), parent=self)

    def _add_evidence(self) -> None:
        hypothesis = self._selected_hypothesis()
        if hypothesis is None:
            return
        if self.research_load_error:
            messagebox.showerror("Research ledger is read-only",
                                 "The stored ledger failed validation. Preserve and repair it before adding records.",
                                 parent=self)
            return
        fields = self._research_form(
            "Attach evidence",
            (("evidence_id", "Evidence ID"), ("source_ref", "Source reference"),
             ("source_sha256", "Source SHA-256"), ("method_ref", "Method reference"),
             ("relation", "Relation: supports / contradicts / contextualizes")),
        )
        if not fields:
            return
        try:
            now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
            self.research_ledger.add_evidence(
                fields["evidence_id"], hypothesis.hypothesis_id,
                relation=fields["relation"], source_ref=fields["source_ref"],
                source_sha256=fields["source_sha256"], method_ref=fields["method_ref"],
                observed_at_utc=now,
            )
            self._persist_research_mutation()
            self._refresh_research_view(hypothesis.hypothesis_id)
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Evidence rejected", str(exc), parent=self)

    def _review_hypothesis(self) -> None:
        hypothesis = self._selected_hypothesis()
        if hypothesis is None:
            return
        if self.research_load_error:
            messagebox.showerror("Research ledger is read-only",
                                 "The stored ledger failed validation. Preserve and repair it before changing records.",
                                 parent=self)
            return
        status = simpledialog.askstring(
            "Review hypothesis",
            "New status: proposed, reviewed, contested, unresolved, withdrawn",
            initialvalue=hypothesis.status, parent=self,
        )
        if status is None:
            return
        reason = simpledialog.askstring("Review reason", "Why is this status being set?", parent=self)
        if reason is None:
            return
        try:
            now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
            self.research_ledger.review_hypothesis(
                hypothesis.hypothesis_id, status.strip().lower(),
                reason=reason, reviewed_at_utc=now,
            )
            self._persist_research_mutation()
            self._refresh_research_view(hypothesis.hypothesis_id)
        except (TypeError, ValueError) as exc:
            messagebox.showerror("Review rejected", str(exc), parent=self)

    def _add_sample_assessment(self) -> None:
        if self.research_load_error:
            messagebox.showerror("Research ledger is read-only",
                                 "The stored ledger failed validation. Preserve and repair it before adding records.",
                                 parent=self)
            return
        fields = self._research_form(
            "Record sample assessment",
            (("sample_id", "Sample ID"), ("protocol_id", "Protocol ID"),
             ("assessment", "PASS / FAIL / INDETERMINATE"),
             ("source_sha256", "Source SHA-256"), ("metric_values", "Metric values as JSON")),
            multiline=("metric_values",),
        )
        if not fields:
            return
        try:
            metrics = json.loads(fields["metric_values"])
            if not isinstance(metrics, dict):
                raise ValueError("Metric values must be a JSON object.")
            now = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
            self.research_ledger.add_sample_assessment(
                fields["sample_id"], fields["protocol_id"], fields["assessment"].upper(),
                measured_at_utc=now, metric_values=metrics,
                source_sha256=fields["source_sha256"],
            )
            self._persist_research_mutation()
            self._refresh_research_view()
        except (TypeError, ValueError, json.JSONDecodeError) as exc:
            messagebox.showerror("Sample assessment rejected", str(exc), parent=self)

    def _verify_research_chain(self) -> None:
        valid = self.research_ledger.verify_chain()
        self.status_text.set("Research hash chain verified" if valid else "Research hash chain INVALID")
        self._refresh_research_view()
        if not valid:
            messagebox.showerror("Research ledger", "The in-memory event chain failed verification.", parent=self)

    def _persist_research_mutation(self) -> None:
        """Persist each accepted event so a successful UI action survives shutdown."""
        try:
            receipt = save_ledger(self.research_ledger, self.research_store_path)
        except ResearchStoreError as exc:
            self.status_text.set(f"Ledger changed in memory but was not saved · {exc}")
            messagebox.showerror("Research ledger save failed", str(exc), parent=self)
            return
        self.status_text.set(
            f"Ledger auto-saved · {receipt['event_count']} events · {receipt['head_sha256'][:12]}"
        )

    def _save_research_ledger(self) -> None:
        if self.research_load_error:
            messagebox.showerror(
                "Research ledger not saved",
                "The original stored ledger failed validation and has been preserved. "
                "Repair or move that file before saving a replacement.",
                parent=self,
            )
            return
        try:
            receipt = save_ledger(self.research_ledger, self.research_store_path)
        except ResearchStoreError as exc:
            messagebox.showerror("Research ledger not saved", str(exc), parent=self)
            return
        self.status_text.set(
            f"Ledger saved · {receipt['event_count']} events · {receipt['snapshot_sha256'][:12]}"
        )
        self._refresh_research_view()

    def _refresh_research_view(self, selected_id: str | None = None) -> None:
        if not hasattr(self, "research_table"):
            return
        for item in self.research_table.get_children():
            self.research_table.delete(item)
        for hypothesis_id in sorted(self.research_ledger.hypotheses):
            hypothesis = self.research_ledger.hypotheses[hypothesis_id]
            evidence_count = len(self.research_ledger.evidence_for(hypothesis_id))
            self.research_table.insert(
                "", "end", iid=hypothesis_id,
                text=hypothesis.statement[:80],
                values=(hypothesis.status, evidence_count, hypothesis.revision),
            )
        if selected_id and self.research_table.exists(selected_id):
            self.research_table.selection_set(selected_id)
            self.research_table.focus(selected_id)
        for item in self.research_events.get_children():
            self.research_events.delete(item)
        for event in self.research_ledger.events[-30:]:
            self.research_events.insert(
                "", "end", values=(event["event_type"], event["event_sha256"])
            )
        snapshot = self.research_ledger.snapshot()
        state = "CHAIN VERIFIED" if self.research_ledger.verify_chain() else "CHAIN INVALID"
        if self.research_load_error:
            state = f"LOAD ERROR · {self.research_load_error}"
        self.research_summary.set(
            f"{len(self.research_ledger.hypotheses)} hypotheses · "
            f"{len(self.research_ledger.evidence)} evidence · "
            f"{len(self.research_ledger.samples)} samples · {state}"
        )
        self._set_research_detail(
            "Select a hypothesis to inspect its statement, scope and attached evidence.\n\n"
            f"Ledger head: {snapshot['head_sha256']}\n"
            f"Snapshot: {snapshot['snapshot_sha256']}\n"
            f"Store: {self.research_store_path}"
        )

    def _show_research_selection(self, _event: object = None) -> None:
        hypothesis = self._selected_hypothesis()
        if hypothesis is None:
            return
        evidence = self.research_ledger.evidence_for(hypothesis.hypothesis_id)
        lines = [
            f"ID: {hypothesis.hypothesis_id}",
            f"Status: {hypothesis.status}",
            f"Revision: {hypothesis.revision}",
            "",
            "STATEMENT",
            hypothesis.statement,
            "",
            "SCOPE",
            hypothesis.scope,
            "",
            f"EVIDENCE ({len(evidence)})",
        ]
        for item in evidence:
            lines.extend((
                f"• {item.evidence_id} · {item.relation}",
                f"  Source: {item.source_ref}",
                f"  SHA-256: {item.source_sha256}",
                f"  Method: {item.method_ref}",
                f"  State: {item.measurement_state}",
            ))
        self._set_research_detail("\n".join(lines))

    def _set_research_detail(self, value: str) -> None:
        self.research_detail.configure(state="normal")
        self.research_detail.delete("1.0", "end")
        self.research_detail.insert("1.0", value)
        self.research_detail.configure(state="disabled")

    def _toggle_theme(self) -> None:
        self._theme_mode = "light" if self._theme_mode == "dark" else "dark"
        self._preferences.update({"theme": self._theme_mode, "font_size": self._font_size})
        _save_preferences(self._preferences)
        for child in self.winfo_children():
            child.destroy()
        self._build()

    def _close(self) -> None:
        self._preferences.update({"theme": self._theme_mode, "font_size": self._font_size})
        _save_preferences(self._preferences)
        self.destroy()

    def calculate(self) -> None:
        try:
            record = evaluate_k3_operation(
                self.left_value.get().strip(),
                self.right_value.get().strip(),
                self.operation.get(),
            )
        except (TypeError, ValueError, ArithmeticError) as exc:
            messagebox.showerror("Некорректная операция K3", str(exc), parent=self)
            self.status_text.set(f"Ввод отклонён · {exc}")
            return

        self.last_result = record
        self.history.insert(0, record)
        del self.history[20:]
        self.result_text.set(record.result_text)
        self._render_result(record)
        self._refresh_history()
        self.status_text.set("Вычисление завершено · точный результат")
    
    def _render_result(self, record: K3WorkbenchResult) -> None:
        p = self._palette
        if record.operation == "compare":
            note = f"Сравнение канонических целых · Δ = {format_k3(record.result_value)}"
        else:
            note = f"{record.operation.upper()} · {len(record.groups)} позиционных групп"
        self.result_note.configure(text=note)
        valuation = "∞ (ноль)" if math.isinf(record.valuation) else str(record.valuation)
        self.metric_vars["radix"].set(f"B = {RADIX}")
        self.metric_vars["depth"].set(f"{record.depth} поз.")
        self.metric_vars["valuation"].set(valuation)
        self.metric_vars["sign"].set("Отрицательный" if record.result_value < 0 else
                                     "Ноль" if record.result_value == 0 else "Положительный")
        self.group_count_label.configure(text=f"{len(record.groups)} групп · LSG слева")
        for row in self.group_table.get_children():
            self.group_table.delete(row)
        for position, coefficient in enumerate(record.groups[:256]):
            contribution = coefficient * (RADIX ** position)
            self.group_table.insert(
                "", "end",
                values=(f"k^{position}", coefficient, f"{contribution:,}".replace(",", " ")),
            )
        if len(record.groups) > 256:
            self.group_table.insert("", "end", values=("…", "…", "Показаны первые 256 групп"))
        self._draw_group_chart()

    def _draw_group_chart(self) -> None:
        canvas = getattr(self, "group_canvas", None)
        if canvas is None:
            return
        p = self._palette
        canvas.delete("all")
        canvas.configure(background=p["surface"])
        record = self.last_result
        if record is None:
            width = max(480, canvas.winfo_width())
            canvas.create_text(width / 2, 95, text="K3 COEFFICIENT PROFILE",
                               fill=p["textMuted"], font=("Segoe UI", 10, "bold"))
            canvas.create_text(width / 2, 120, text="Выполните операцию, чтобы увидеть реальные позиционные коэффициенты.",
                               fill=p["textMuted"], font=("Segoe UI", 9))
            canvas.configure(scrollregion=(0, 0, width, 205))
            return

        groups = record.groups
        step = 54
        left = 52
        chart_width = max(canvas.winfo_width(), left + len(groups) * step + 28)
        top, bottom = 24, 158
        canvas.create_text(13, top, text="999", fill=p["textMuted"], anchor="w",
                           font=("Cascadia Mono", 8))
        canvas.create_text(20, bottom, text="0", fill=p["textMuted"], anchor="w",
                           font=("Cascadia Mono", 8))
        for value in (0, 250, 500, 750, 999):
            y = bottom - (value / 999.0) * (bottom - top)
            canvas.create_line(left, y, chart_width - 12, y, fill=p["border"], dash=(2, 4))
        for index, coefficient in enumerate(groups):
            x = left + index * step + 11
            bar_height = (coefficient / 999.0) * (bottom - top)
            color = p["accent"] if coefficient else p["surfaceActive"]
            canvas.create_rectangle(x, bottom - bar_height, x + 27, bottom,
                                   fill=color, outline="")
            canvas.create_text(x + 13, bottom + 12, text=f"k^{index}",
                               fill=p["textMuted"], font=("Cascadia Mono", 8))
            canvas.create_text(x + 13, max(top - 1, bottom - bar_height - 12),
                               text=str(coefficient), fill=p["textSecondary"],
                               font=("Cascadia Mono", 8))
        canvas.create_text(left, 9, text="КОЭФФИЦИЕНТЫ K3  ·  0–999",
                           fill=p["textMuted"], anchor="w", font=("Segoe UI", 8, "bold"))
        canvas.configure(scrollregion=(0, 0, chart_width, 205))

    def _refresh_history(self) -> None:
        self.history_list.delete(0, "end")
        for item in self.history:
            label = f"{item.operation:<9} {item.result_text}"
            self.history_list.insert("end", label)

    def _restore_history(self, _event: object) -> None:
        selection = self.history_list.curselection()
        if not selection:
            return
        index = selection[0]
        if index >= len(self.history):
            return
        record = self.history[index]
        self.left_value.set(record.left_text)
        self.right_value.set(record.right_text)
        self.operation.set(record.operation)
        self.last_result = record
        self.result_text.set(record.result_text)
        self._render_result(record)
        self.status_text.set("Запись восстановлена из локальной истории")

    def load_example(self) -> None:
        self.left_value.set("1k1")
        self.right_value.set("999")
        self.operation.set("add")
        self.calculate()

    def clear_inputs(self) -> None:
        self.left_value.set("")
        self.right_value.set("")
        self.left_entry.focus_set()
        self.status_text.set("Поля ввода очищены")

    def copy_result(self) -> None:
        if self.last_result is None:
            self.status_text.set("Нет результата для копирования")
            return
        self.clipboard_clear()
        self.clipboard_append(self.last_result.result_text)
        self.status_text.set("Результат скопирован")

    def _calculate_shortcut(self, _event: object) -> str:
        self.calculate()
        return "break"

    def _clear_shortcut(self, _event: object) -> str:
        self.clear_inputs()
        return "break"

    def _copy_shortcut(self, _event: object) -> str:
        self.copy_result()
        return "break"

    def _escape_shortcut(self, _event: object) -> str:
        try:
            self.focus_set()
        except tk.TclError:
            pass
        return "break"


def main() -> int:
    """Launch the packaged Kaskad research workbench."""
    KaskadWorkbench().mainloop()
    return 0


__all__ = ["K3WorkbenchResult", "KaskadWorkbench", "evaluate_k3_operation", "load_claim_registry", "main"]


if __name__ == "__main__":
    raise SystemExit(main())
