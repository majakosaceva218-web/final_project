from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

import lab1
import lab2
import lab3
import lab4
import lab5
import lab6
import lab7
import lab8
from lab9.main import main as run_lab9
from lab10 import main as run_lab10

console = Console()

STUDENT = "Косачёва Майя"
GROUP = "2163"


def run_subtasks(lab_title: str, tasks: dict[str, tuple[str, callable]]) -> None:
    """Внутреннее меню для выбора задания внутри лабораторной работы."""
    while True:
        table = Table(title=lab_title, box=box.ROUNDED, border_style="cyan")
        table.add_column("№", style="bold yellow", justify="center", width=5)
        table.add_column("Задание", style="white")

        for key, (title, _) in tasks.items():
            table.add_row(key, title)

        table.add_row("A", "[bold green]Запустить все задания по очереди[/bold green]")
        table.add_row("0", "[bold red]Вернуться в главное меню[/bold red]")
        console.print()
        console.print(table)

        sub = console.input("\n[bold green]Выберите задание:[/bold green] ").strip().upper()
        if sub == "0":
            break
        elif sub == "A":
            for title, func in tasks.values():
                console.print(f"\n[bold magenta]>>> {title}[/bold magenta]")
                func()
            console.input("\n[dim]Нажмите Enter, чтобы продолжить...[/dim]")
        elif sub in tasks:
            title, func = tasks[sub]
            console.print(f"\n[bold magenta]>>> {title}[/bold magenta]")
            func()
            console.input("\n[dim]Нажмите Enter, чтобы продолжить...[/dim]")
        else:
            console.print("[bold red]Неверный выбор! Введите номер задания, A или 0.[/bold red]")


def run_lab1() -> None:
    run_subtasks("Лабораторная работа №1 — Линейные и разветвляющиеся алгоритмы", {
        "1": ("Задание 1: Площадь круга и длина окружности", lab1.task_1_1),
        "2": ("Задание 2: Вычисление кусочной функции (ввод x и a)", lab1.task_1_2),
        "3": ("Задание 3: Логическое условие (слизевик)", lab1.task_1_3),
    })


def run_lab2() -> None:
    run_subtasks("Лабораторная работа №2 — Списки, кортежи и срезы", {
        "1": ("Пакет 2.1, задание 1: Вычисление массива y", lab2.task_2_1_1),
        "2": ("Пакет 2.1, задание 2: Распределение оценок студентов", lab2.task_2_1_2),
        "3": ("Пакет 2.1, задание 3: Объединение и срез кортежей", lab2.task_2_1_3),
        "4": ("Пакет 2.2, задание 1: Распределение культур по кортежам", lab2.task_2_2_1),
        "5": ("Пакет 2.2, задание 2: Утроение списка и срез [::3]", lab2.task_2_2_2),
    })


def run_lab3() -> None:
    run_subtasks("Лабораторная работа №3 — Двумерные списки и матрицы", {
        "1": ("Пакет 3.1, задание 1: Матрица 5x4 и удаление столбцов", lab3.task_3_1_1),
        "2": ("Пакет 3.1, задание 2: Минимум среди максимумов строк", lab3.task_3_1_2),
        "3": ("Пакет 3.1, задание 3: Заполнение матрицы 4x4", lab3.task_3_1_3),
        "4": ("Пакет 3.2, задание 1: Поиск возрастающих и убывающих рядов", lab3.task_3_2_1),
        "5": ("Пакет 3.2, задание 2: Побочная диагональ матрицы 4x4", lab3.task_3_2_2),
    })


def run_lab4() -> None:
    run_subtasks("Лабораторная работа №4 — Словари и конструкция match-case", {
        "1": ("Пакет 4.1, задание 1: Словарь скоростей и время участков", lab4.task_4_1_1),
        "2": ("Пакет 4.1, задание 2: Обновление вложенного словаря прибора", lab4.task_4_1_2),
        "3": ("Пакет 4.2, задание 4 (осн.): Классификация точек (if-elif-else)", lab4.task_4_2_1),
        "4": ("Пакет 4.2, задание 4 (доп.): Классификация точек (match-case)", lab4.task_4_2_2),
    })


def run_lab5() -> None:
    run_subtasks("Лабораторная работа №5 — Генераторы списков и выражения-генераторы", {
        "1": ("Пакет 5.1, задание 2: Фильтрация оксидов по содержанию O2", lab5.task_5_1_1),
        "2": ("Пакет 5.2, задание 3: Обработка журнала состояний устройств", lab5.task_5_2_1),
        "3": ("Пакет 5.2, доп. задание: Сравнение списков и генераторов", lab5.task_5_2_2),
    })


def run_lab6() -> None:
    run_subtasks("Лабораторная работа №6 — Пользовательские функции", {
        "1": ("Задание 1: Расчёт энергопотребления приборов", lab6.task_6_1),
        "2": ("Задание 2: Калибровка датчика температуры", lab6.task_6_2),
    })


def run_lab7() -> None:
    run_subtasks("Лабораторная работа №7 — Декомпозиция и обработка серий данных", {
        "1": ("Задание 1: Отчёт по серии измерений", lab7.task_7_1),
        "2": ("Задание 2: Общая сводка и средние по столбцам", lab7.task_7_2),
    })


LABS = {
    "1": ("Лабораторная работа №1 — Линейные и разветвляющиеся алгоритмы", run_lab1),
    "2": ("Лабораторная работа №2 — Списки, кортежи и срезы", run_lab2),
    "3": ("Лабораторная работа №3 — Двумерные списки и матрицы", run_lab3),
    "4": ("Лабораторная работа №4 — Словари и конструкция match-case", run_lab4),
    "5": ("Лабораторная работа №5 — Генераторы списков и выражения-генераторы", run_lab5),
    "6": ("Лабораторная работа №6 — Пользовательские функции", run_lab6),
    "7": ("Лабораторная работа №7 — Декомпозиция и обработка серий данных", run_lab7),
    "8": ("Лабораторная работа №8 — Функции-генераторы (yield)", lab8.task_8_1),
    "9": ("Лабораторная работа №9 — Анализ баллов испытаний и предупреждения", run_lab9),
    "10": ("Лабораторная работа №10 — Обработка расхода воды из файла", run_lab10),
}


def show_menu() -> None:
    console.print()
    header = (
        f"[bold cyan]ИТОГОВЫЙ ПРОЕКТ ПО ПРОГРАММИРОВАНИЮ[/bold cyan]\n"
        f"Студент: [bold white]{STUDENT}[/bold white] | Группа: [bold white]{GROUP}[/bold white]"
    )
    console.print(Panel(header, border_style="bright_blue", box=box.DOUBLE))

    table = Table(title="Главное меню лабораторных работ (ЛР №1 – №10)", box=box.ROUNDED, border_style="cyan")
    table.add_column("№", style="bold yellow", justify="center", width=5)
    table.add_column("Название работы", style="white")

    for key, (title, _) in LABS.items():
        table.add_row(key, title)

    table.add_row("0", "[bold red]Выход из программы[/bold red]")
    console.print(table)


def main() -> None:
    while True:
        show_menu()
        choice = console.input("\n[bold green]Введите номер лабораторной работы (1-10 или 0):[/bold green] ").strip()

        if choice == "0":
            console.print(Panel("[bold green]Работа программы завершена. До свидания![/bold green]", border_style="green"))
            break
        elif choice in LABS:
            title, func = LABS[choice]
            console.print(f"\n[bold magenta]>>> Открыта: {title}[/bold magenta]")
            func()
            if choice in ("8", "9", "10"):
                console.input("\n[dim]Нажмите Enter, чтобы вернуться в главное меню...[/dim]")
        else:
            console.print("[bold red]Ошибка: неверный пункт меню. Введите число от 0 до 10.[/bold red]")


if __name__ == "__main__":
    main()

