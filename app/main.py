# -*- coding: utf-8 -*-
from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow


def _qt_webengine_dirs() -> tuple[Path, Path]:
    base = Path(tempfile.gettempdir()) / "uav_plane_qtwebengine"
    cache_dir = base / "cache"
    storage_dir = base / "storage"
    cache_dir.mkdir(parents=True, exist_ok=True)
    storage_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir, storage_dir


def _prepare_qt_webengine_environment() -> None:
    os.environ.setdefault("QTWEBENGINE_DISABLE_SANDBOX", "1")
    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS", "--disable-gpu --no-sandbox")
    os.environ.setdefault("QT_OPENGL", "software")


def _configure_qt_webengine_profile() -> None:
    # Keep WebEngine data in a writable temp directory and avoid GPU/sandbox
    # issues on Windows desktop launches.
    cache_dir, storage_dir = _qt_webengine_dirs()

    from PySide6.QtWebEngineCore import QWebEngineProfile

    profile = QWebEngineProfile.defaultProfile()
    profile.setCachePath(str(cache_dir))
    profile.setPersistentStoragePath(str(storage_dir))


def main() -> int:
    _prepare_qt_webengine_environment()
    application = QApplication(sys.argv)
    _configure_qt_webengine_profile()
    window = MainWindow()
    window.show()
    return application.exec()


if __name__ == "__main__":
    raise SystemExit(main())
