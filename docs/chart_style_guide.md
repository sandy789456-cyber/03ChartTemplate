# Chart Style Guide

PlotTemplate Visualization Standards

---

# Design Philosophy

A chart should answer a business question within 5 seconds.

Priority:

1. Clarity
2. Accuracy
3. Consistency
4. Aesthetics

---

# Titles

Good examples:

```text
Monthly Sales Trend
Revenue by Product Category
Customer Age Distribution
```

Avoid:

```text
Chart 1
Sales Data
Figure A
```

---

# Labels

Axis labels should always describe the metric.

Examples:

```text
Sales
Revenue
Customer Count
Conversion Rate
```

---

# Gridlines

Use light gridlines to improve readability.

Purpose:

* Guide visual comparison
* Reduce cognitive effort

Avoid heavy gridlines.

---

# Legends

Show legends only when multiple series exist.

Recommended:

* Grouped Bar Chart
* Multi-Line Chart

Not required:

* Bar Chart
* Histogram
* Box Plot

---

# Data Labels

Show labels when:

* Less than 10 categories
* Executive presentations
* Static reports

Hide labels when:

* High-density charts
* Interactive dashboards

---

# Theme Consistency

All charts should inherit styling from the active theme.

Avoid:

```python
color="#4E79A7"
```

Use:

```python
from theme import COLORS

color=COLORS["primary"]
```

Benefits:

* Consistent appearance
* Easier maintenance
* Theme switching support

---

# Theme-Aware Design

Charts should remain readable under:

* Executive Theme
* Consulting Theme
* Dark Theme
* Minimal Theme

Guidelines:

* Avoid hardcoded colors
* Avoid low-contrast text
* Use theme variables whenever possible

---

# Figure Size Standards

Dashboard:

```python
figsize=(8, 4)
```

Standard:

```python
figsize=(10, 6)
```

Presentation:

```python
figsize=(12, 7)
```

---

# DPI Standards

Draft:

```text
150 DPI
```

Production:

```text
300 DPI
```

Presentation:

```text
300 DPI
```

---

# Golden Rule

Good visualization is not about decoration.

Good visualization is about communication.
