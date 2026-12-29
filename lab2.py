from rich.console import Console
from rich.panel import Panel

console = Console()


def task_2_1_1() -> None:
    """Пакет 2.1, задание 1: Вычисление массива значений y по спискам x, z и кортежу r."""
    x = [5.1, -0.5, -4.7, -2.2, 8.5]
    z = [5, 7, -10, -10, 6]
    r = (0.8, -1.4)

    multiplier = abs(r[0] - r[1]) ** 0.5
    y = [round((xi**2 + zi**2) * multiplier, 2) for xi, zi in zip(x, z)]

    console.print(Panel(f"x = {x}\nz = {z}\nr = {r}\n[bold green]y = {y}[/bold green]", title="Пакет 2.1 — Задание 1"))


def task_2_1_2() -> None:
    """Пакет 2.1, задание 2: Распределение баллов студентов по категориям оценок."""
    stud_result = [63, 100, 0, 25, 53, 86, 89, 97, 40, 74, 32, 71, 14, 54, 59, 79, 37, 56, 84, 5]

    excellent = [s for s in stud_result if s >= 90]
    good = [s for s in stud_result if 70 <= s < 90]
    satisfactory = [s for s in stud_result if 55 <= s < 70]
    unsatisfactory = [s for s in stud_result if s < 55]

    text = (
        f"[bold green]Отлично:[/bold green] {excellent} (Кол-во: {len(excellent)})\n"
        f"[bold cyan]Хорошо:[/bold cyan] {good} (Кол-во: {len(good)})\n"
        f"[bold yellow]Удовлетворительно:[/bold yellow] {satisfactory} (Кол-во: {len(satisfactory)})\n"
        f"[bold red]Неудовлетворительно:[/bold red] {unsatisfactory} (Кол-во: {len(unsatisfactory)})"
    )
    console.print(Panel(text, title="Пакет 2.1 — Задание 2"))


def task_2_1_3() -> None:
    """Пакет 2.1, задание 3: Объединение, сортировка и срез кортежей скоростей."""
    speeds_1 = (12.5, 14.7, 13.2, 15.0, 16.3)
    speeds_2 = (14.0, 15.5, 16.7, 17.2, 18.0)

    result_tuple = tuple(sorted(speeds_1 + speeds_2)[2:7])

    text = (
        f"speeds_1 = {speeds_1}\n"
        f"speeds_2 = {speeds_2}\n"
        f"[bold green]Новый кортеж (с 3-го по 7-й): {result_tuple}[/bold green]"
    )
    console.print(Panel(text, title="Пакет 2.1 — Задание 3"))


def task_2_2_1() -> None:
    """Пакет 2.2, задание 1: Распределение культур по кортежам."""
    console.print("[cyan]Введите коды культур (начинаются с 1 — ягоды, 2 — зерновые, 3 — бобовые). Для завершения введите 'Стоп'.[/cyan]")
    zapisi = []
    while True:
        vvod = input("Культура: ").strip()
        if vvod == "Стоп":
            break
        if not vvod or vvod[0] not in "123":
            continue
        if vvod in zapisi:
            continue
        zapisi.append(vvod)

    berries = tuple(a for a in zapisi if a[0] == "1")
    zernovie = tuple(a for a in zapisi if a[0] == "2")
    bobovie = tuple(a for a in zapisi if a[0] == "3")

    text = (
        f"[bold green]Ягоды:[/bold green] {berries}\n"
        f"[bold yellow]Зерновые:[/bold yellow] {zernovie}\n"
        f"[bold cyan]Бобовые:[/bold cyan] {bobovie}"
    )
    console.print(Panel(text, title="Пакет 2.2 — Задание 1"))


def task_2_2_2() -> None:
    """Пакет 2.2, задание 2: Утроение списка и выбор каждого третьего элемента."""
    nums = list(range(-8, 2))
    repeated_nums = nums * 3
    result = repeated_nums[::3]

    text = (
        f"Исходный список: {nums}\n"
        f"Утроенный список: {repeated_nums}\n"
        f"[bold green]Каждый третий элемент: {result}[/bold green]"
    )
    console.print(Panel(text, title="Пакет 2.2 — Задание 2"))
