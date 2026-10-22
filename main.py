import sys

from PySide6 import QtWidgets

from dashboard import DashboardWindow


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = DashboardWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
