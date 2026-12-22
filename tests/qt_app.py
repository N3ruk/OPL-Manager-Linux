"""One application for GUI tests; dispose it while PyQt is still available."""
import atexit
from PyQt6 import sip
from PyQt6.QtCore import QEvent
from PyQt6.QtWidgets import QApplication
from opl_manager.window_theme import release_native_theme


def shutdown(app):
    if not sip.isdeleted(app):
        release_native_theme(app)
        app.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        sip.delete(app)


app = QApplication.instance()
if app is None:
    app = QApplication([])
    atexit.register(shutdown, app)
