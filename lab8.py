from rich.console import Console
from rich.panel import Panel

console = Console()


def get_overdue(records: list[tuple[str, int, int]]):
    """Генератор просроченных книг."""
    for title, limit_days, actual_days in records:
        if actual_days > limit_days:
            yield (title, actual_days - limit_days)


def filter_overdue(overdue_records, min_days: int):
    """Генератор отбора по минимальной просрочке."""
    for title, delay in overdue_records:
        if delay >= min_days:
            yield (title, delay)


def task_8_1() -> None:
    """Лабораторная работа №8: Генераторы и потоковая фильтрация просроченных книг."""
    data = [
        ('Атлас', 14, 18),
        ('Словарь', 7, 7),
        ('Альбом', 10, 12),
        ('Сборник', 20, 16),
    ]

    all_overdue = list(get_overdue(data))
    min_2 = list(filter_overdue(get_overdue(data), 2))
    min_3 = list(filter_overdue(get_overdue(data), 3))
    empty_res = list(get_overdue([]))

    gen = get_overdue(data)
    first_pass = list(gen)
    second_pass = list(gen)

    gen_new = get_overdue(data)
    new_pass = list(gen_new)

    text = (
        f"[bold cyan]Все просроченные:[/bold cyan] {all_overdue}\n"
        f"[bold cyan]Минимум 2 дня:[/bold cyan] {min_2}\n"
        f"[bold cyan]Минимум 3 дня:[/bold cyan] {min_3}\n"
        f"[dim]Пустой список: {empty_res}[/dim]\n\n"
        f"[bold yellow]Проверка исчерпаемости генератора:[/bold yellow]\n"
        f"Первый проход: {first_pass}\n"
        f"Второй проход: {second_pass}\n"
        f"[bold green]Новый генератор: {new_pass}[/bold green]"
    )
    console.print(Panel(text, title="Лабораторная работа №8 — Генераторы"))

