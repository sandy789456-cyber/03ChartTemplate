data/
├── sales_category.csv      # bar
├── sales_monthly.csv       # line + area
├── sales_region.csv        # grouped_bar
├── marketing.csv           # scatter + bubble
├── customer_age.csv        # histogram + boxplot
├── revenue_mix.csv         # donut + treemap
├── profit_bridge.csv       # waterfall
└── funnel.csv              # funnel

| CSV                  | 可用圖表               | 必要欄位                         |
| -------------------- | ------------------ | ---------------------------- |
| `sales_category.csv` | bar                | `category`, `sales`          |
| `sales_monthly.csv`  | line, area         | `Month`, `Sales`             |
| `sales_region.csv`   | grouped_bar        | `Year`, `Region`, `Sales`    |
| `marketing.csv`      | scatter, bubble    | `AdSpend`, `Sales`, `Profit` |
| `customer_age.csv`   | histogram, boxplot | `Age`                        |
| `revenue_mix.csv`    | donut, treemap     | `Segment`, `Revenue`         |
| `profit_bridge.csv`  | waterfall          | `Category`, `Value`          |
| `funnel.csv`         | funnel             | `Stage`, `Count`             |


data/
├── sales_category.csv
├── sales_monthly.csv
├── sales_region.csv
├── marketing.csv
├── customer_age.csv
├── revenue_mix.csv
├── profit_bridge.csv
└── funnel.csv


| Chart       | CSV                |
| ----------- | ------------------ |
| bar         | sales_category.csv |
| grouped_bar | sales_region.csv   |
| line        | sales_monthly.csv  |
| area        | sales_monthly.csv  |
| scatter     | marketing.csv      |
| bubble      | marketing.csv      |
| histogram   | customer_age.csv   |
| boxplot     | customer_age.csv   |
| donut       | revenue_mix.csv    |
| treemap     | revenue_mix.csv    |
| waterfall   | profit_bridge.csv  |
| funnel      | funnel.csv         |
