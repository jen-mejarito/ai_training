import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Vision Trainer")
        self.setGeometry(100, 100, 800, 600)

        self.btn_download = QPushButton("Download Images", self)
        self.btn_download.move(50, 50)
        self.btn_download.clicked.connect(self.download_images)

    def download_images(self):
        print("Start image crawling...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainApp()
    win.show()
    sys.exit(app.exec_())
