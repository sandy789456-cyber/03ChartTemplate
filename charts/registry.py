from charts.bar_chart import plot as bar_plot
from charts.grouped_bar_chart import plot as grouped_bar_plot

from charts.line_chart import plot as line_plot
from charts.area_chart import plot as area_plot

from charts.scatter_chart import plot as scatter_plot
from charts.bubble_chart import plot as bubble_plot

from charts.histogram_chart import plot as histogram_plot
from charts.boxplot_chart import plot as boxplot_plot

from charts.donut_chart import plot as donut_plot
from charts.treemap_chart import plot as treemap_plot

from charts.waterfall_chart import plot as waterfall_plot
from charts.funnel_chart import plot as funnel_plot


CHARTS = {

    "bar": bar_plot,
    "grouped_bar": grouped_bar_plot,

    "line": line_plot,
    "area": area_plot,

    "scatter": scatter_plot,
    "bubble": bubble_plot,

    "histogram": histogram_plot,
    "boxplot": boxplot_plot,

    "donut": donut_plot,
    "treemap": treemap_plot,

    "waterfall": waterfall_plot,
    "funnel": funnel_plot,
}

