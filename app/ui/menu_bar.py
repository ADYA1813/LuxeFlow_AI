"""
LuxeFlow AI
Application Menu Bar
"""


def create_menu(window):

    menu = window.menuBar()

    file_menu = menu.addMenu("File")

    file_menu.addAction("New Project")
    file_menu.addAction("Open Project")
    file_menu.addSeparator()
    file_menu.addAction("Exit")

    edit_menu = menu.addMenu("Edit")

    edit_menu.addAction("Undo")
    edit_menu.addAction("Redo")

    view_menu = menu.addMenu("View")

    view_menu.addAction("Dashboard")
    view_menu.addAction("Logs")

    tools_menu = menu.addMenu("Tools")

    tools_menu.addAction("Settings")

    help_menu = menu.addMenu("Help")

    help_menu.addAction("About")