import math
from rich.console import Console
from rich.panel import Panel

console = Console()


def task_1_1() -> None:
    """Лабораторная работа №1, задание 1: Вычисление площади круга и длины окружности."""
    R = 5
    S = math.pi * R**2
    C = 2 * math.pi * R

    text = f"Радиус R = {R}\n[bold green]Площадь S = {S:.2f}, Длина окружности C = {C:.2f}[/bold green]"
    console.print(Panel(text, title="Лабораторная работа №1 — Задание 1"))


def task_1_2() -> None:
    """Лабораторная работа №1, задание 2: Вычисление значений функций f(x), y и z."""
    try:
        x = float(input("Введите значение x (для логарифма x должен быть > 0): "))
        a = float(input("Введите значение a: "))
    except ValueError:
        console.print("[bold red]Ошибка: необходимо ввести числовые значения![/bold red]")
        return

    f_x = math.log(x) if x > 0 else 0

    if x > 3:
        y = (x + 1) ** 2
    else:
        if a + x <= 0 or math.log(a + x) == 0:
            console.print("[bold red]Ошибка: недопустимые значения (a + x <= 0 или ln(a + x) == 0)![/bold red]")
            return
        y = (a + 2 * a**3) / ((x + a) ** 3 + (math.sin(x)) ** 2 / math.log(a + x))

    if x * y > 0:
        z = (f_x + y) ** 2 - math.sqrt(f_x * y)
    elif x * y < 0:
        z = (f_x + y) ** 2 + math.sqrt(abs(f_x * y))
    else:
        z = (f_x + y) ** 2

    text = (
        f"Введённое значение x = {x}\n"
        f"Введённое значение a = {a}\n"
        f"Значение функции f(x) = [cyan]{f_x:.4f}[/cyan]\n"
        f"[bold green]Результат вычислений y = {y:.4f}[/bold green]\n"
        f"[bold green]Результат вычислений z = {z:.4f}[/bold green]"
    )
    console.print(Panel(text, title="Лабораторная работа №1 — Задание 2"))


def task_1_3() -> None:
    """Лабораторная работа №1, задание 3: Логическое условие движения слизевика к пище."""
    distance = 85
    light_level = 30

    is_distance_ok = distance <= 120
    is_light_ok = 10 < light_level < 50
    will_move = is_distance_ok and is_light_ok

    text = (
        f"Расстояние до пищи: {distance} см\n"
        f"Уровень освещённости: {light_level} лк\n"
        f"[bold green]Ответ: Будет ли слизевик продвигаться к пище? -> {will_move}[/bold green]"
    )
    console.print(Panel(text, title="Лабораторная работа №1 — Задание 3"))
