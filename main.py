import sys
import main
from PySide6.QtWidgets import QApplication

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = main.DigitalMakerUI()
    window.show()
    sys.exit(app.exec())