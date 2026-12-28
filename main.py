from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from lab9.main import main as run_lab9
from lab10 import main as run_lab10

console = Console()

# Укажите здесь ваши реальные имя, фамилию и номер группы:
STUDENT = "Косачёва Майя"
GROUP = "2163"

LABS = {
    "1": ("Лабораторная работа №9 — Анализ баллов испытаний и генератор предупреждений", run_lab9),
    "2": ("Лабораторная работа №10 — Обработка данных расхода воды из файла", run_lab10),
}


def show_menu() -> None:
    console.print()
    header = (
        f"[bold cyan]ИТОГОВЫЙ ПРОЕКТ ПО ПРОГРАММИРОВАНИЮ[/bold cyan]\n"
        f"Студент: [bold white]{STUDENT}[/bold white] | Группа: [bold white]{GROUP}[/bold white]"
    )
    console.print(Panel(header, border_style="bright_blue", box=box.DOUBLE))

    table = Table(title="Главное меню лабораторных работ", box=box.ROUNDED, border_style="cyan")
    table.add_column("№", style="bold yellow", justify="center", width=5)
    table.add_column("Название работы", style="white")

    for key, (title, _) in LABS.items():
        table.add_row(key, title)

    table.add_row("0", "[bold red]Выход из программы[/bold red]")
    console.print(table)


def main() -> None:
    while True:
        show_menu()
        choice = console.input("\n[bold green]Введите номер пункта меню:[/bold green] ").strip()

        if choice == "0":
            console.print(Panel("[bold green]Работа программы завершена. До свидания![/bold green]", border_style="green"))
            break
        elif choice in LABS:
            title, func = LABS[choice]
            console.print(f"\n[bold magenta]>>> Запуск: {title}[/bold magenta]\n")
            func()
            console.input("\n[dim]Нажмите Enter, чтобы вернуться в главное меню...[/dim]")
        else:
            console.print("[bold red]Ошибка: неверный пункт меню. Попробуйте снова.[/bold red]")


if __name__ == "__main__":
    main()
