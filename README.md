# PlotTemplate

Reusable Python Chart Templates for Business Analytics, Reporting, and Data Visualization.

PlotTemplate converts standardized CSV datasets into presentation-ready charts with reusable templates, validation, centralized themes, and dashboard composition capabilities.

---

# Gallery

## Comparison

![Bar Chart](examples/bar.png)

Compare values across categories.

---

## Trend Analysis

![Area Chart](examples/area.png)

Visualize growth and change over time.

---

## Relationship Analysis

![Bubble Chart](examples/bubble.png)

Analyze relationships across multiple variables.

---

## Distribution Analysis

![Histogram](examples/histogram.png)

Understand frequency distribution and concentration.

---

## Financial Analysis

![Waterfall Chart](examples/waterfall.png)

Explain how a total changes through positive and negative contributions.

---

# Dashboard Prototype

## Executive Dashboard

![Executive Dashboard](examples/executive_dashboard.png)

Single-page dashboard generated from one connected CSV dataset.

Included components:

* KPI Cards
* Product Performance
* Revenue Mix
* Monthly Trend

This prototype demonstrates how individual chart templates can be composed into business dashboards.

---

# Architecture

```text
CSV
 ↓
Load Data
 ↓
Validate Columns
 ↓
Load Theme
 ↓
Apply Style
 ↓
Generate Chart
 ↓
Export PNG
```

---

# Features

* Reusable chart templates
* CSV-driven workflow
* Registry-based architecture
* Column validation
* Theme manager
* Multiple themes
* Dashboard composition
* Consistent styling
* PNG export
* Documentation and gallery

---

# Supported Charts

| Chart             | Category      |
| ----------------- | ------------- |
| Bar Chart         | Comparison    |
| Grouped Bar Chart | Comparison    |
| Line Chart        | Trend         |
| Area Chart        | Trend         |
| Scatter Plot      | Relationship  |
| Bubble Chart      | Relationship  |
| Histogram         | Distribution  |
| Box Plot          | Distribution  |
| Donut Chart       | Part-to-Whole |
| Treemap           | Part-to-Whole |
| Waterfall Chart   | Financial     |
| Funnel Chart      | Conversion    |

---

# Theme System

Theme files:

```text
themes/
├── executive.py
├── consulting.py
├── dark.py
└── minimal.py
```

Available themes:

| Theme      | Description                   |
| ---------- | ----------------------------- |
| executive  | Business reporting style      |
| consulting | Consulting presentation style |
| dark       | Dashboard style               |
| minimal    | Clean grayscale style         |

Switch theme:

```python
THEME_NAME = "executive"
```

Examples:

```python
THEME_NAME = "consulting"

THEME_NAME = "dark"

THEME_NAME = "minimal"
```

---

# Dashboard Components

Current dashboard prototype:

```text
Executive Dashboard

├── KPI Card × 3
├── Bar Chart × 1
├── Donut Chart × 1
└── Area Chart × 1
```

Generated from:

```text
data/dashboard_sales.csv
```

Dashboard workflow:

```text
CSV
 ↓
KPI Calculation
 ↓
Chart Composition
 ↓
Executive Dashboard
```

---

# Quick Start

Select a chart:

```python
CHART_NAME = "bar"

DATA_FILE = "data/sales_category.csv"
```

Run:

```bash
python main.py
```

Output:

```text
output/bar.png
```

---

# Generate Dashboard

Run:

```bash
python dashboard_main.py
```

Output:

```text
output/executive_dashboard.png
```

---

# Project Structure

```text
PlotTemplate/
│
├── README.md
│
├── charts/
├── dashboards/
├── data/
├── docs/
├── examples/
├── output/
├── themes/
│
├── main.py
├── dashboard_main.py
│
├── exporter.py
├── data_loader.py
├── validators.py
├── chart_requirements.py
│
├── theme_manager.py
├── theme.py
└── style.py
```

---

# Documentation

* docs/chart_catalog.md
* docs/chart_style_guide.md
* docs/color_palette_guide.md
* docs/development_notes.md
* docs/code_architecture_guide.md

---

# Roadmap

## V1.0

Completed

* Chart Templates
* CSV Loader
* Registry Pattern
* Validation Layer
* PNG Export

---

## V1.5

Completed

* Documentation
* Gallery
* Theme Foundation

---

## V2.0

Completed

* Theme Manager
* Executive Theme
* Consulting Theme
* Dark Theme
* Minimal Theme
* Centralized Style Configuration

---

## V2.0 Alpha

Completed

* Executive Dashboard Prototype
* KPI Card Components
* Multi-Chart Layout
* Dashboard Composition

---

## V3.0

Future

* Auto Chart Selection
* Report Generator
* HTML Export
* Interactive Charts

---

# Project Evolution

```text
V1
Chart Templates
        ↓
V2
Visualization Framework
        ↓
V2 Alpha
Dashboard Prototype
        ↓
V3
Business Reporting Framework
```

---

# License

MIT License
