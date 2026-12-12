"""Методика оценки ПО, сравнение ПП и сравнение архитектур (Задания 22, 24, 25, 30)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class SoftwareScore:
    name: str
    functionality: float  # вес 0.35
    reliability: float    # вес 0.25
    cost_tco: float       # вес 0.25
    usability: float      # вес 0.15

    WEIGHTS: Dict[str, float] = None  # type: ignore[assignment]

    def total_weighted_score(self) -> float:
        w = {"func": 0.35, "rel": 0.25, "cost": 0.25, "use": 0.15}
        return round(
            self.functionality * w["func"]
            + self.reliability * w["rel"]
            + self.cost_tco * w["cost"]
            + self.usability * w["use"],
            2,
        )

    def verdict(self) -> str:
        score = self.total_weighted_score()
        if score >= 8.5:
            return "Рекомендовано к внедрению"
        if score >= 6.5:
            return "Пригодно с доработками"
        return "Не рекомендуется"


def compare_software_products() -> List[Dict[str, object]]:
    """Сравнительный анализ «1С:Управление торговлей 11» и «МойСклад» (Задания 24, 25)."""
    products = [
        SoftwareScore("1С:Управление торговлей 11", functionality=9.5, reliability=9.0, cost_tco=7.5, usability=8.0),
        SoftwareScore("МойСклад (SaaS)", functionality=7.0, reliability=8.5, cost_tco=7.0, usability=8.5),
    ]
    return [
        {
            "name": p.name,
            "functionality": p.functionality,
            "reliability": p.reliability,
            "cost_tco": p.cost_tco,
            "usability": p.usability,
            "total_score": p.total_weighted_score(),
            "verdict": p.verdict(),
        }
        for p in products
    ]


def compare_architectures() -> List[Dict[str, str]]:
    """Сравнение локальной, клиент-серверной и облачной архитектур (Задание 22)."""
    return [
        {
            "architecture": "Локальная",
            "scalability": "Низкая (1-5 ПК)",
            "capex": "Минимальные",
            "reliability": "Низкая (риск потери данных на одном ПК)",
            "use_case": "Малый медпункт",
        },
        {
            "architecture": "Клиент-серверная (On-Premise)",
            "scalability": "Высокая",
            "capex": "Высокие (свой сервер и админ)",
            "reliability": "Высокая (RAID, резервное копирование)",
            "use_case": "Крупный оптовый аптечный склад",
        },
        {
            "architecture": "Облачная (Cloud / SaaS)",
            "scalability": "Очень высокая (эластичная)",
            "capex": "Низкие (подписка OPEX)",
            "reliability": "Очень высокая (SLA 99.9%+)",
            "use_case": "Сеть аптек, B2B-портал, мобильные сервисы",
        },
    ]
