
from validators import validate_columns
from chart_requirements import REQUIRED_COLUMNS

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from data_loader import load_data
from charts.registry import CHARTS
from exporter import save_chart

# 移除舊git
# Remove-Item -Recurse -Force .git

# ==========================================
# 設定區
# ==========================================

# CHART_NAME = "bar"
# DATA_FILE = "data/sales_category.csv"


# CHART_NAME = "line"
# DATA_FILE = "data/sales_monthly.csv"


# CHART_NAME = "donut"
# DATA_FILE = "data/revenue_mix.csv"

# CHART_NAME = "area"
# DATA_FILE = "data/sales_monthly.csv"

# CHART_NAME = "boxplot"
# DATA_FILE = "data/customer_age.csv"

# CHART_NAME = "funnel"
# DATA_FILE = "data/funnel.csv"

# CHART_NAME = "bubble"
# DATA_FILE = "data/marketing.csv"

# CHART_NAME = "grouped_bar"
# DATA_FILE = "data/sales_region.csv"

# CHART_NAME = "histogram"
# DATA_FILE = "data/customer_age.csv"


# # 與bubble_chart共用data
# CHART_NAME = "scatter"
# DATA_FILE = "data/marketing.csv"

# CHART_NAME = "treemap"
# DATA_FILE = "data/revenue_mix.csv"

CHART_NAME = "waterfall"
DATA_FILE = "data/profit_bridge.csv"

# ==========================================
# 載入資料
# ==========================================

df = load_data(DATA_FILE)

required = REQUIRED_COLUMNS[CHART_NAME]

validate_columns(
    df,
    required
)


print("\nData Preview")
print(df.head())


# ==========================================
# 繪圖
# ==========================================

plot_func = CHARTS[CHART_NAME]

fig, ax = plot_func(df)


# ==========================================
# 存檔
# ==========================================

save_chart(
    fig,
    f"{CHART_NAME}.png"
)


# ==========================================
# 關閉 Figure
# ==========================================

plt.close(fig)

print("\nDone")