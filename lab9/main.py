from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from . import data
from .calculations import calculate_summary
from .generators import warning_generator

console = Console()


def show_raw_data(scores_data: dict, threshold: float) -> None:
    table = Table(title=f"Исходные баллы испытаний (Порог: {threshold})")
    table.add_column("Объект", style="cyan", justify="center")
    table.add_column("Результаты испытаний", style="white")

    if not scores_data:
        console.print("[yellow]Данные об испытаниях отсутствуют.[/yellow]")
        return

    for obj_name, scores in scores_data.items():
        scores_str = ", ".join(map(str, scores)) if scores else "[dim]Нет результатов испытаний[/dim]"
        table.add_row(obj_name, scores_str)

    console.print(table)


def show_summary(scores_data: dict, threshold: float) -> None:
    summary = calculate_summary(scores_data, threshold)
    if not summary:
        console.print("[yellow]Нет данных для формирования сводки.[/yellow]")
        return

    table = Table(title=f"Сводка результатов испытаний (Порог: {threshold})")
    table.add_column("Объект", style="cyan", justify="center")
    table.add_column("Кол-во", justify="right")
    table.add_column("Мин.", justify="right")
    table.add_column("Макс.", justify="right")
    table.add_column("Средний балл", justify="right")
    table.add_column("Статус", justify="center")

    for row in summary:
        if row['average'] is None:
            table.add_row(row['object'], "0", "-", "-", "-", "[dim]Нет данных[/dim]")
        else:
            status_style = (
                "[bold red]ПРЕДУПРЕЖДЕНИЕ[/bold red]"
                if row['status'] == 'Предупреждение'
                else "[green]Норма[/green]"
            )
            table.add_row(
                row['object'],
                str(row['count']),
                str(row['min']),
                str(row['max']),
                f"{row['average']:.2f}",
                status_style
            )

    console.print(table)


def show_warnings(scores_data: dict, threshold: float) -> None:
    warnings = list(warning_generator(scores_data, threshold))

    if not warnings:
        console.print(Panel("[green]Предупреждений не обнаружено.[/green]", title="Предупреждения"))
        return

    lines = [
        f"⚠️ Объект [bold cyan]{obj}[/bold cyan]: средний балл [bold red]{avg:.2f}[/bold red] (порог: {threshold})"
        for obj, avg in warnings
    ]
    console.print(Panel("\n".join(lines), title="[bold red]Список предупреждений[/bold red]", border_style="red"))


def main() -> None:
    while True:
        console.print("\n[bold]Меню Лабораторной №9 (Баллы испытаний):[/bold]")
        console.print("1 — Просмотр исходных баллов")
        console.print("2 — Сводка результатов")
        console.print("3 — Показать предупреждения")
        console.print("0 — Вернуться в главное меню")

        choice = input("Выберите действие: ").strip()

        if choice == '1':
            show_raw_data(data.TEST_SCORES, data.THRESHOLD)
        elif choice == '2':
            show_summary(data.TEST_SCORES, data.THRESHOLD)
        elif choice == '3':
            show_warnings(data.TEST_SCORES, data.THRESHOLD)
        elif choice == '0':
            console.print("[bold green]Выход из Лабораторной №9.[/bold green]")
            break
        else:
            console.print("[bold yellow]Неизвестная команда! Введите 1, 2, 3 или 0.[/bold yellow]")

            



if __name__ == '__main__':
    main()


  



