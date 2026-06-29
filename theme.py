from theme_manager import get_theme


# THEME_NAME = "executive"
# THEME_NAME = "consulting"
# THEME_NAME = "dark"
THEME_NAME = "minimal"

CURRENT_THEME = get_theme(THEME_NAME)


COLORS = CURRENT_THEME["colors"]

FIGSIZE = CURRENT_THEME["figure"]["figsize"]

TITLE_SIZE = CURRENT_THEME["figure"]["title_size"]
LABEL_SIZE = CURRENT_THEME["figure"]["label_size"]
TICK_SIZE = CURRENT_THEME["figure"]["tick_size"]