import random
from rich.console import Console
from rich.panel import Panel

console = Console()


def task_4_1_1() -> None:
    """Пакет 4.1, задание 1: Словарь зафиксированных скоростей и расчёт времени."""
    segment_length = 4
    speeds = {
        1: round(random.uniform(0.83, 1.67), 2),
        2: round(random.uniform(0.83, 1.67), 2),
        3: round(random.uniform(0.83, 1.67), 2),
        4: round(random.uniform(0.83, 1.67), 2),
    }

    time_2 = segment_length / speeds[2]
    time_3 = segment_length / speeds[3]
    total_time_2_3 = time_2 + time_3

    text = (
        f"Словарь зафиксированных скоростей (м/с): {speeds}\n"
        f"Время прохождения второго участка: [cyan]{time_2:.2f} с[/cyan]\n"
        f"Время прохождения третьего участка: [cyan]{time_3:.2f} с[/cyan]\n"
        f"[bold green]Общее время на втором и третьем участках: {total_time_2_3:.2f} с[/bold green]"
    )
    console.print(Panel(text, title="Пакет 4.1 — Задание 1 (Вариант 2)"))


def task_4_1_2() -> None:
    """Пакет 4.1, задание 2: Обновление значений во вложенном словаре прибора."""
    d = {
        "Поглотитель света": {
            "Материал": "Пигмент",
            "Диапазон нм": {"От": 380, "До": 700},
            "Пики поглощения": {"Пик 1": 420, "Пик 2": 680},
            "Калибровка прибора": False,
        }
    }

    d["Поглотитель света"]["Калибровка прибора"] = True
    d["Поглотитель света"]["Диапазон нм"]["От"] = 400
    d["Поглотитель света"]["Диапазон нм"]["До"] = 660
    d["Поглотитель света"]["Пики поглощения"]["Пик 2"] = 660

    console.print(Panel(f"[bold green]Результат:[/bold green] {d}", title="Пакет 4.1 — Задание 2 (Вариант 5)"))


def task_4_2_1() -> None:
    """Пакет 4.2, задание 1: Классификация точек через условный оператор if-elif-else."""
    points = [
        {"x": 5, "y": 7, "color": "красный"},
        {"x": -3, "y": 0, "color": "зелёный"},
        {"x": 0, "y": 0, "color": "синий"},
        {"x": 10, "y": -10, "color": "красный"},
    ]

    lines = []
    for p in points:
        if p["x"] > 0 and p["color"] == "красный":
            cat = "Положительный красный"
        elif p["x"] < 0 and p["color"] in ("зеленый", "зелёный"):
            cat = "Отрицательный зеленый"
        elif p["x"] == 0 and p["y"] == 0:
            cat = "Начало координат"
        else:
            cat = "Прочие точки"
        lines.append(f"{p} -> [bold cyan]{cat}[/bold cyan]")

    console.print(Panel("\n".join(lines), title="Пакет 4.2 — Задание 4 (Основное, if-elif-else)"))


def task_4_2_2() -> None:
    """Пакет 4.2, задание 2: Классификация точек через конструкцию match-case."""
    points = [
        {"x": 5, "y": 7, "color": "красный"},
        {"x": -3, "y": 0, "color": "зелёный"},
        {"x": 0, "y": 0, "color": "синий"},
        {"x": 10, "y": -10, "color": "красный"},
    ]

    lines = []
    for p in points:
        match p:
            case {"x": x, "color": "красный"} if x > 0:
                cat = "Положительный красный"
            case {"x": x, "color": "зеленый" | "зелёный"} if x < 0:
                cat = "Отрицательный зеленый"
            case {"x": 0, "y": 0}:
                cat = "Начало координат"
            case _:
                cat = "Прочие точки"
        lines.append(f"{p} -> [bold green]{cat}[/bold green]")

    console.print(Panel("\n".join(lines), title="Пакет 4.2 — Задание 4 (Доп. задание, match-case)"))
