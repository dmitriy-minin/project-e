"""Задание 30. Комплексное задание: полный мини-проект ИС «Аптечный склад»."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from main import run_full_demo

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

run_full_demo()
