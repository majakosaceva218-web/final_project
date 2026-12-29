import random
from rich.console import Console
from rich.panel import Panel

console = Console()


def task_3_1_1() -> None:
    """Пакет 3.1, задание 1: Генерация матрицы 5x4 из 0 и 1 и удаление средних столбцов."""
    lst = range(2)
    nums = []

    for _ in range(5):
        row = [random.choice(lst) for _ in range(4)]
        nums.append(row)

    orig_lines = "\n".join(str(row) for row in nums)

    for row in nums:
        row.pop(2)
        row.pop(1)

    res_lines = "\n".join(f"[{row[0]:<2} {row[1]:<2}]" for row in nums)

    text = f"[bold cyan]Исходная матрица (5x4):[/bold cyan]\n{orig_lines}\n\n[bold green]После удаления 2-го и 3-го столбцов:[/bold green]\n{res_lines}"
    console.print(Panel(text, title="Пакет 3.1 — Задание 1"))


def task_3_1_2() -> None:
    """Пакет 3.1, задание 2: Поиск минимума среди максимумов строк матрицы 4x4."""
    nums = [[random.randint(1, 100) for _ in range(4)] for _ in range(4)]

    matrix_lines = "\n".join(str(row) for row in nums)
    lol = []
    max_lines = []

    for row in nums:
        m = max(row)
        lol.append(m)
        max_lines.append(f"max {row} = {m}")

    min_of_max = min(lol)
    text = (
        f"[bold cyan]Матрица 4x4:[/bold cyan]\n{matrix_lines}\n\n"
        f"{chr(10).join(max_lines)}\n\n"
        f"[bold green]Минимум среди максимумов: {min_of_max}[/bold green]"
    )
    console.print(Panel(text, title="Пакет 3.1 — Задание 2"))


def task_3_1_3() -> None:
    """Пакет 3.1, задание 3: Заполнение матрицы 4x4 ('paper' и 'cucumber')."""
    capsule = [[None] * 4 for _ in range(4)]
    orig_lines = "\n".join(str(row) for row in capsule)

    for i in range(4):
        for j in range(4):
            if j < 2:
                capsule[i][j] = "paper"
            else:
                capsule[i][j] = "cucumber"

    done_lines = "\n".join(f"{row[0]}|{row[1]}|{row[2]}|{row[3]}" for row in capsule)
    text = f"[bold cyan]Исходная капсула:[/bold cyan]\n{orig_lines}\n\n[bold green]Результат (done):[/bold green]\n{done_lines}"
    console.print(Panel(text, title="Пакет 3.1 — Задание 3"))


def task_3_2_1() -> None:
    """Пакет 3.2, задание 1: Поиск строк со строго возрастающими и убывающими значениями."""
    lol = [[random.randint(1, 10) for _ in range(4)] for _ in range(9)]
    matrix_lines = "\n".join(str(row) for row in lol)

    growing = []
    falling = []

    for i in range(9):
        if lol[i][0] < lol[i][1] < lol[i][2] < lol[i][3]:
            growing.append(i + 1)
        if lol[i][0] > lol[i][1] > lol[i][2] > lol[i][3]:
            falling.append(i + 1)

    text = (
        f"[bold cyan]Таблица показателей (9x4):[/bold cyan]\n{matrix_lines}\n\n"
        f"[bold green]Стабильно росли (номера продуктов): {growing}[/bold green]\n"
        f"[bold yellow]Стабильно падали (номера продуктов): {falling}[/bold yellow]"
    )
    console.print(Panel(text, title="Пакет 3.2 — Задание 1"))


def task_3_2_2() -> None:
    """Пакет 3.2, задание 2: Элементы побочной диагонали матрицы 4x4, максимум и минимум."""
    matrix = [[random.randint(1, 10) for _ in range(4)] for _ in range(4)]
    matrix_lines = "\n".join(str(row) for row in matrix)

    side_diagonal = [matrix[i][3 - i] for i in range(4)]
    max_val = max(side_diagonal)
    min_val = min(side_diagonal)

    text = (
        f"[bold cyan]Сгенерированная матрица 4x4:[/bold cyan]\n{matrix_lines}\n\n"
        f"Элементы побочной диагонали: {side_diagonal}\n"
        f"[bold green]Максимальное значение побочной диагонали: {max_val}[/bold green]\n"
        f"[bold yellow]Минимальное значение побочной диагонали: {min_val}[/bold yellow]"
    )
    console.print(Panel(text, title="Пакет 3.2 — Задание 2"))
