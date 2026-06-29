from themes.executive import THEME as EXECUTIVE
from themes.consulting import THEME as CONSULTING
from themes.dark import THEME as DARK
from themes.minimal import THEME as MINIMAL


THEMES = {
    "executive": EXECUTIVE,
    "consulting": CONSULTING,
    "dark": DARK,
    "minimal": MINIMAL,
}


def get_theme(theme_name):

    if theme_name not in THEMES:
        raise ValueError(
            f"Theme not found: {theme_name}. "
            f"Available themes: {list(THEMES.keys())}"
        )

    return THEMES[theme_name]

