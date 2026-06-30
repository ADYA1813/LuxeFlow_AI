"""
LuxeFlow AI
Application Theme
"""


def get_dark_theme():
    return """

    QMainWindow{
        background:#1e1e1e;
    }

    QListWidget{
        background:#252526;
        color:white;
        font-size:13pt;
        border:none;
        padding:8px;
    }

    QListWidget::item{
        padding:12px;
        border-radius:8px;
    }

    QListWidget::item:selected{
        background:#0e639c;
    }

    QLabel{
        color:white;
    }

    QMenuBar{
        background:#2d2d30;
        color:white;
    }

    QMenuBar::item:selected{
        background:#0e639c;
    }

    QStatusBar{
        background:#2d2d30;
        color:white;
    }

    QFrame{
        background:#2d2d30;
        border-radius:12px;
        border:1px solid #444;
    }

    """