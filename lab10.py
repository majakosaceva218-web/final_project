import os
from rich.console import Console
from rich.panel import Panel

console = Console()


def read_data(filename: str) -> list[str] | None:
    """Читает строки из файла. При отсутствии файла выводит сообщение и возвращает None."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError:
        console.print(f"[bold red]Ошибка: исходный файл '{filename}' не найден.[/bold red]")
        return None


def main() -> None:
    # Находим путь к папке проекта, чтобы файлы water.txt и summary.txt всегда лежали рядом
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, 'water.txt')
    output_path = os.path.join(base_dir, 'summary.txt')

    lines = read_data(input_path)

    # Если файл не найден — завершаем работу до записи результата
    if lines is None:
        return

    measurements = [int(line.strip()) for line in lines if line.strip()]
    count = len(measurements)
    total = sum(measurements)
    average = total / count if count > 0 else 0.0

    with open(output_path, 'w', encoding='utf-8') as out_file:
        out_file.write(f"Измерений: {count}\n")
        out_file.write(f"Всего: {total} л\n")
        out_file.write(f"Средний расход: {average:.1f} л\n")

    console.print("[bold green]Обработка завершена. Результат записан в summary.txt.[/bold green]")

    with open(output_path, 'r', encoding='utf-8') as f:
        result_text = f.read().strip()

    console.print(Panel(result_text, title="Содержимое summary.txt", border_style="cyan"))


if __name__ == '__main__':
    main()
