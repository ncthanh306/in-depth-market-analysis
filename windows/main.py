 import os, sys, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineSettings

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_local_server(directory):
    handler = partial(QuietHandler, directory=str(directory))
    server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return port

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
            port = start_local_server(html.parent)
            view.load(QUrl(f'http://127.0.0.1:{port}/{html.name}'))

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MarketViewer()
    window.show()
    sys.exit(app.exec())
