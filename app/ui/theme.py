"""
LuxeFlow AI
Professional Theme Engine
Version 2.0
"""

# -------------------------
# Color Palette
# -------------------------

PRIMARY = "#7C3AED"          # Purple
PRIMARY_HOVER = "#8B5CF6"

ACCENT = "#A855F7"

SUCCESS = "#22C55E"
WARNING = "#F59E0B"
ERROR = "#EF4444"

BACKGROUND = "#0F172A"
SURFACE = "#1E293B"
CARD = "#273449"

TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#CBD5E1"

BORDER = "#334155"

SIDEBAR = "#111827"

# -------------------------
# Global Style
# -------------------------

def get_dark_theme():

    return f"""

    QMainWindow {{
        background:{BACKGROUND};
    }}

    QWidget {{
        background:{BACKGROUND};
        color:{TEXT_PRIMARY};
        font-family:Segoe UI;
        font-size:11pt;
    }}

    QListWidget {{
        background:{SIDEBAR};
        border:none;
        padding:12px;
    }}

    QListWidget::item {{
        padding:14px;
        border-radius:10px;
        margin:4px;
    }}

    QListWidget::item:selected {{
        background:{PRIMARY};
    }}

    QLabel {{
        color:{TEXT_PRIMARY};
        background:transparent;
    }}

    QPushButton {{

        background:{PRIMARY};

        color:white;

        border:none;

        border-radius:10px;

        padding:10px;

        font-weight:bold;
    }}

    QPushButton:hover {{
        background:{PRIMARY_HOVER};
    }}

    QFrame {{

        background:{CARD};

        border:1px solid {BORDER};

        border-radius:16px;
    }}

    QStatusBar {{

        background:{SURFACE};

        color:{TEXT_PRIMARY};
    }}

    QMenuBar {{

        background:{SURFACE};

        color:{TEXT_PRIMARY};
    }}

    QMenuBar::item:selected {{
        background:{PRIMARY};
    }}

    """