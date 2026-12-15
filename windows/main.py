import os, sys
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineSettings

class MarketViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('PHÂN TÍCH THỊ TRƯỜNG - TradingView')
        self.resize(1440, 900)
        view = QWebEngineView(self)
        settings = view.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, False)
        self.setCentralWidget(view)
        html = Path(__file__).resolve().parent.parent / 'index.html'
        if not html.exists():
            html = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parent)) / 'index.html'
        if not html.exists():
            QMessageBox.critical(self, 'Thiếu giao diện', f'Không tìm thấy index.html: {html}')
        else:
            view.load(QUrl.fromLocalFile(str(html)))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MarketViewer()
    window.show()
    sys.exit(app.exec())
