from pathlib import Path
import sys
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtWidgets import QApplication

app = QApplication(sys.argv)
base_dir = Path(__file__).resolve().parent
ui_path = base_dir / "interface" / "interface_of_main_window" / "main_window.ui"
ui_file = QFile(str(ui_path))
loader = QUiLoader()
window = loader.load(ui_file)
ui_file.close()

window.show()
sys.exit(app.exec())
