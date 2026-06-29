# Code Architecture Guide

PlotTemplate V2.0

Purpose:

Understand the relationship between modules and how data flows through the system.

---

# High-Level Architecture

```text
CSV
 ↓
data_loader.py
 ↓
validators.py
 ↓
registry.py
 ↓
charts/*.py
 ↓
theme.py
 ↓
style.py
 ↓
exporter.py
 ↓
PNG
```

Dashboard Mode:

```text
CSV
 ↓
data_loader.py
 ↓
dashboards/
 ↓
theme.py
 ↓
style.py
 ↓
exporter.py
 ↓
Dashboard PNG
```

---

# main.py

Purpose:

Main entry point for generating a single chart.

Responsibilities:

* Select chart type
* Select CSV file
* Load data
* Call validation
* Generate chart
* Export PNG

Example:

```python
CHART_NAME = "bar"

DATA_FILE = "data/sales_category.csv"
```

Workflow:

```text
main.py
 ↓
load_data()
 ↓
validate_columns()
 ↓
plot()
 ↓
save_chart()
```

---

# dashboard_main.py

Purpose:

Main entry point for generating dashboards.

Difference from main.py:

main.py generates one chart.

dashboard_main.py generates multiple visual components on one page.

Workflow:

```text
dashboard_main.py
 ↓
load_data()
 ↓
plot_dashboard()
 ↓
save_chart()
```

Output:

```text
executive_dashboard.png
```

---

# data_loader.py

Purpose:

Read external CSV files.

Example:

```python
df = load_data(
    "data/sales_category.csv"
)
```

Responsibility:

Convert CSV into pandas DataFrame.

Output:

```python
DataFrame
```

Used by:

* main.py
* dashboard_main.py

---

# chart_requirements.py

Purpose:

Define required columns for each chart.

Example:

```python
REQUIRED_COLUMNS = {

    "bar": [
        "Category",
        "Sales"
    ],

    "bubble": [
        "AdSpend",
        "Sales",
        "Profit"
    ]
}
```

Benefit:

Avoid chart failures caused by missing columns.

---

# validators.py

Purpose:

Check whether required columns exist.

Example:

```python
validate_columns(
    df,
    "bubble"
)
```

Validation:

```text
Bubble Chart

Requires:

AdSpend
Sales
Profit
```

If a column is missing:

```text
ValueError
```

will be raised.

---

# registry.py

Purpose:

Centralized chart registration.

Problem:

Without Registry Pattern:

Every new chart requires editing main.py.

Solution:

Store all chart mappings in one place.

Example:

```python
CHARTS = {

    "bar": bar_plot,

    "line": line_plot,

    "bubble": bubble_plot
}
```

Usage:

```python
plot_func = CHARTS[chart_name]
```

Benefit:

New charts can be added without modifying core workflow.

---

# charts/

Purpose:

Store chart implementations.

Structure:

```text
charts/

bar_chart.py
line_chart.py
area_chart.py
bubble_chart.py
...
```

Each chart contains:

```python
def plot(df):
```

Input:

```python
DataFrame
```

Output:

```python
Figure
Axes
```

Chart modules should only focus on visualization logic.

---

# theme.py

Purpose:

Select active theme.

Example:

```python
THEME_NAME = "executive"
```

Responsibilities:

* Load theme configuration
* Expose colors
* Expose typography settings

Output:

```python
COLORS

FIGSIZE

TITLE_SIZE
```

Used by:

All charts.

---

# theme_manager.py

Purpose:

Manage available themes.

Example:

```python
executive

consulting

dark

minimal
```

Workflow:

```text
theme.py
 ↓
theme_manager.py
 ↓
themes/*.py
```

Benefit:

Switch theme without touching chart code.

---

# themes/

Purpose:

Store visual theme definitions.

Structure:

```text
themes/

executive.py
consulting.py
dark.py
minimal.py
```

Contains:

```python
THEME = {

    "colors": {},

    "figure": {}
}
```

---

# style.py

Purpose:

Apply global matplotlib settings.

Responsibilities:

* Font size
* Grid style
* Text color
* Figure size

Example:

```python
apply_style()
```

Difference from theme.py:

theme.py

defines values.

style.py

applies values.

---

# exporter.py

Purpose:

Save charts to output folder.

Example:

```python
save_chart(
    fig,
    "bar.png"
)
```

Output:

```text
output/bar.png
```

Benefit:

Centralized export logic.

---

# dashboards/

Purpose:

Compose multiple visual elements.

Example:

```text
KPI Cards

Bar Chart

Donut Chart

Area Chart
```

All generated from one CSV.

Workflow:

```text
dashboard_sales.csv
 ↓
KPI Calculation
 ↓
Chart Components
 ↓
Executive Dashboard
```

---

# Executive Dashboard

Current Layout:

```text
+--------------------------------------+
| KPI 1 | KPI 2 | KPI 3 |
+--------------------------------------+

+-------------+-------------+
| Bar | Donut |
+-------------+-------------+

+---------------------------+
| Area Trend |
+---------------------------+
```

Purpose:

Demonstrate chart composition capability.

---

# Full System Flow

Single Chart:

```text
CSV
 ↓
Data Loader
 ↓
Validator
 ↓
Registry
 ↓
Chart
 ↓
Theme
 ↓
Style
 ↓
Exporter
 ↓
PNG
```

Dashboard:

```text
CSV
 ↓
Data Loader
 ↓
Dashboard Module
 ↓
Theme
 ↓
Style
 ↓
Exporter
 ↓
Dashboard PNG
```

---

# Key Design Principles

1. Separation of Concerns

Each module should have one responsibility.

---

2. Reusability

Charts should be reusable.

---

3. Theme Independence

Chart logic should not depend on colors.

---

4. Extensibility

New charts should require minimal changes.

---

5. Documentation First

Code should be understandable months later.
