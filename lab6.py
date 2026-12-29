from rich.console import Console
from rich.panel import Panel

console = Console()


def energy(power: float, hours: float) -> float:
    return power * hours / 1000


def task_6_1() -> None:
    """Лабораторная работа №6, задание 1: Расчёт энергопотребления приборов и вклада мощных устройств."""
    devices = [
        ("Насос", 800, 3),
        ("Лампа", 40, 8),
        ("Нагреватель", 1500, 2),
        ("Вентилятор", 100, 5),
        ("Резерв", 500, 0),
    ]

    p = energy(800, 3)
    u = energy(40, 8)
    k = energy(1500, 2)

    all_list = [(name, energy(power, hours)) for name, power, hours in devices]

    big_list = []
    total_sum = 0.0
    big_sum = 0.0

    for name, val in all_list:
        total_sum += val
        if val > 1:
            big_list.append((name, val))
            big_sum += val

    percent = None if total_sum == 0 else round(big_sum / total_sum * 100, 2)

    test_devices = [("Резерв", 500, 0)]
    test_list = [(name, energy(power, hours)) for name, power, hours in test_devices]
    test_total = sum(val for _, val in test_list)
    test_percent = None if test_total == 0 else 0

    text = (
        f"Насос: {p} кВт·ч | Лампа: {u} кВт·ч | Нагреватель: {k} кВт·ч\n"
        f"Все приборы: {all_list}\n"
        f"[bold cyan]Расход > 1 кВт·ч:[/bold cyan] {big_list}\n"
        f"[bold green]Общий расход:[/bold green] {total_sum} кВт·ч | [bold green]Вклад отобранных:[/bold green] {percent} %\n"
        f"[dim]Проверка резерва — расход: {test_total} кВт·ч, доля: {test_percent}[/dim]"
    )
    console.print(Panel(text, title="Лабораторная работа №6 — Задание 1"))


def correct_temperature(value: float, offset: float = 0.5) -> float:
    return value + offset


def calculate_stats(value: float, offsets: list[float]):
    corrected = {off: round(correct_temperature(value, off), 2) for off in offsets}
    valid = [off for off, temp in corrected.items() if 21 <= temp <= 22]
    diff = max(corrected.values()) - min(corrected.values())
    return corrected, valid, diff


def task_6_2() -> None:
    """Лабораторная работа №6, задание 2: Калибровка датчика температуры с поправками."""
    value = 21.3
    offsets = [-0.3, 0, 0.5, 1.2]

    single_1 = round(correct_temperature(value), 2)
    single_2 = round(correct_temperature(value, 1.2), 2)
    single_3 = round(correct_temperature(value, -0.3), 2)

    corrected_1, valid_1, diff_1 = calculate_stats(value, offsets)
    corrected_2, valid_2, diff_2 = calculate_stats(18.7, offsets)

    text = (
        f"Одиночные вызовы для 21.3: {single_1}, {single_2}, {single_3}\n\n"
        f"[bold cyan]Расчёт для value = 21.3:[/bold cyan]\n"
        f"Словарь: {corrected_1} | Подходящие поправки: {valid_1} | Размах: {round(diff_1, 2)}\n\n"
        f"[bold yellow]Расчёт для value = 18.7:[/bold yellow]\n"
        f"Словарь: {corrected_2} | Подходящие поправки: {valid_2} | Размах: {round(diff_2, 2)}"
    )
    console.print(Panel(text, title="Лабораторная работа №6 — Задание 2"))
