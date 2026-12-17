"""Загрузчик для Render.com: сам распаковывает архив бота и запускает bot.py."""

from __future__ import annotations

import os
import runpy
import sys
import zipfile
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parent
    app_dir = root / "chess_academy_bot"

    if not (app_dir / "bot.py").exists():
        archive = None
        for name in ("chess_academy_bot.zip", "bot.txt", "chess_academy_bot.txt"):
            cand = root / name
            if cand.exists():
                archive = cand
                break
        if archive is None:
            raise FileNotFoundError("Не найден архив chess_academy_bot.zip (или bot.txt) рядом с main.py")
        with zipfile.ZipFile(archive, "r") as zf:
            zf.extractall(root)

    os.chdir(app_dir)
    sys.path.insert(0, str(app_dir))
    runpy.run_path(str(app_dir / "bot.py"), run_name="__main__")


if __name__ == "__main__":
    main()
