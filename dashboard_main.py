import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

from data_loader import load_data
from dashboards.executive_dashboard import plot_dashboard
from exporter import save_chart


DATA_FILE = "data/dashboard_sales.csv"


df = load_data(DATA_FILE)

fig = plot_dashboard(df)

save_chart(
    fig,
    "executive_dashboard.png"
)

plt.close(fig)

print("Dashboard generated successfully.")