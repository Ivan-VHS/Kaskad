# Kaskad — System Control Center

**Главное приложение-навигатор:** `control-center/index.html`

Единая навигация по математическим основаниям K3, claim ledger, proof obligations, конечным вычислениям, контрпримерным картам, публикациям и Workbench.

## Запуск

Из корня репозитория: `python -m http.server 8080 --directory control-center`

Откройте `http://localhost:8080`.

## Проверка

`python control-center/validate.py`

## Главное приложение

**Kaskad Workbench** — `desktop/kaskad_desktop.py`

Desktop-поверхность точных конечных операций K3 и позиционной инспекции.

## Слои проекта

### Системные приложения

- **Research Workbench** — `native/research_workbench/src`: Нативная исследовательская поверхность; entrypoint находится внутри исходного слоя. [partial]
- **Research Search** — `native/research_search/src/main.c`: Поиск исследовательских данных. [partial]
- **K3 Desktop** — `desktop/kaskad_desktop.py`: Пользовательский Workbench. [primary]

### Вспомогательные приложения

- **Foundation Validator** — `scripts/validate-foundation.mjs`: Проверка математических оснований. [tool]
- **Framework Mathematics** — `scripts/validate-framework-mathematics.mjs`: Проверка математических контрактов. [tool]
- **K3 Claim Graph** — `scripts/validate_k3_claim_graph.py`: Проверка графа утверждений. [tool]
- **Book Edition Validator** — `scripts/validate-book-edition.mjs`: Проверка редакции книги. [tool]

### Системы и подсистемы

- **K3 Core** — `src/kaskad_k3/core.py`: Точные операции positional K3. [primary]
- **Proof Frontier** — `src/kaskad_k3/proof_frontier.py`: Учёт открытых proof obligations. [partial]
- **Research Ledger** — `src/kaskad_k3/research_ledger.py`: Прослеживаемость исследовательских записей. [partial]
- **Function Access** — `native/function_access/src/main.c`: Нативная граница доступа к функциям. [partial]

### Фреймворки и математические контракты

- **Formal Layer** — `formal`: Формальные математические структуры. [partial]
- **Research Package** — `pyproject.toml`: Python-пакет эталонной реализации. [primary]
- **Reaper Binding** — `.architecture/reaper-backend-binding.v1.json`: Ограниченный контракт интеграции. [docs]
- **Schemas** — `schemas`: Схемы исследовательских данных. [partial]

### Графика и дизайн

- **IVHS Color System** — `design-system/ivhs-color-system-v1.css`: Общие цветовые токены. [primary]
- **Kaskad Jade Brand** — `assets/kaskad-jade-brand.svg`: Векторная идентичность проекта. [docs]
- **Identity Tokens** — `assets/identity/tokens.css`: Цветовые и интерфейсные токены. [docs]
- **Research Website** — `site`: Публикационная и навигационная поверхность. [partial]

### Остальные исследовательские слои

- **Book Sources** — `book`: Канонический книжный материал. [docs]
- **Research Records** — `research`: Первичные научные записи. [partial]
- **Documentation** — `docs`: Методология и исследовательская документация. [docs]
- **CI Workflows** — `.github/workflows`: Научная верификация и качество. [tool]

## Definition of done

Наличие пути в каталоге не означает полной реализации. Готовность подтверждается согласованными кодом, тестами, документацией, совместимостью и CI evidence. Host-приложения, прототипы и документационные контракты маркируются отдельно.
