import random
import sys
import time
from rich.console import Console
from rich.panel import Panel

console = Console()


def task_5_1_1() -> None:
    """Пакет 5.1, задание 2: Фильтрация оксидов по содержанию кислорода и расчёт средней степени окисления."""
    oxides = [
        {"form": "Fe2O3", "oxid_state": 3, "O_%": 30},
        {"form": "SO3", "oxid_state": 6, "O_%": 60},
        {"form": "CO2", "oxid_state": 4, "O_%": 50},
        {"form": "ZnO", "oxid_state": 2, "O_%": 40},
    ]

    good_oxides = []
    states = []

    for item in oxides:
        if item["O_%"] > 40:
            good_oxides.append(item["form"])
            states.append(item["oxid_state"])

    avg_state = sum(states) / len(states)
    text = (
        f"Исходный список оксидов: {oxides}\n\n"
        f"[bold green]Оксиды (O_% > 40): {good_oxides}, средняя степень окисления: {avg_state}[/bold green]"
    )
    console.print(Panel(text, title="Пакет 5.1 — Задание 2 (Вариант 1)"))


def task_5_2_1() -> None:
    """Пакет 5.2, задание 3: Преобразование журнала состояний устройств в булеву матрицу."""
    logs = [
        ["Исправен", "Низкий заряд", -1],
        ["Ошибка", "Исправен", "Исправен"],
        ["Исправен", "Исправен", "Отключен"],
    ]

    res = []
    for row in logs:
        new_row = []
        for item in row:
            is_working = item in ("Исправен", "Низкий заряд")
            new_row.append(is_working)
        res.append(new_row)

    text = (
        f"Исходные логи: {logs}\n\n"
        f"[bold green]Результат тестирования: {res}[/bold green]"
    )
    console.print(Panel(text, title="Пакет 5.2 — Задание 3 (Вариант 5)"))


def task_5_2_2() -> None:
    """Пакет 5.2, доп. задание: Сравнение списков и генераторов по времени и объёму памяти."""
    start_1 = time.time()
    list_1 = [random.uniform(0, 100) for _ in range(100000)]
    list_2 = [x for x in list_1 if x > 50]
    end_1 = time.time()
    time_list = end_1 - start_1
    mem_list = sys.getsizeof(list_1) + sys.getsizeof(list_2)

    start_2 = time.time()
    gen_1 = (random.uniform(0, 100) for _ in range(100000))
    gen_2 = (x for x in gen_1 if x > 50)
    end_2 = time.time()
    time_gen = end_2 - start_2
    mem_gen = sys.getsizeof(gen_1) + sys.getsizeof(gen_2)

    text = (
        f"[bold cyan]Списки:[/bold cyan] время = {time_list:.6f} сек., память = {mem_list} байт\n"
        f"[bold green]Генераторы:[/bold green] время = {time_gen:.6f} сек., память = {mem_gen} байт"
    )
    console.print(Panel(text, title="Пакет 5.2 — Сравнение списков и генераторов"))
