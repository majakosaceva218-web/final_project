from rich.console import Console
from rich.panel import Panel

console = Console()

DATA = {
    'А': list((2, 3, 4)),
    'Б': list((5, 7, 6)),
    'В': [],
    'Г': list((1, 2, 3)),
}
THRESHOLD = 4


def avg(vals: list) -> float | None:
    if len(vals) == 0:
        return None
    return sum(vals) / len(vals)


def above(vals: list, t: float) -> int:
    k = 0
    for x in vals:
        if x > t:
            k += 1
    return k


def report(vals: list, t: float) -> dict:
    return {
        'count': len(vals),
        'avg': avg(vals),
        'above': above(vals, t)
    }


def summary(d: dict, t: float) -> dict:
    reps = {}
    all_vals = []
    tot_above = 0
    high = []

    for name, vals in d.items():
        r = report(vals, t)
        reps[name] = r
        tot_above += r['above']
        all_vals = all_vals + vals
        if r['avg'] is not None and r['avg'] > t:
            high.append(name)

    return {
        'reports': reps,
        'total_count': len(all_vals),
        'total_above': tot_above,
        'overall_avg': avg(all_vals),
        'high_objects': high
    }


def col_avg(m: list[list]) -> list[float]:
    if len(m) == 0:
        return []
    res = []
    for col in zip(*m):
        res.append(sum(col) / len(col))
    return res


def task_7_1() -> None:
    """Лабораторная работа №7, задание 1: Отчёт по серии измерений и граничные проверки."""
    r1 = report(DATA['А'], THRESHOLD)
    r2 = report([], THRESHOLD)
    r3 = report([4], THRESHOLD)
    r4 = report([5], THRESHOLD)

    text = (
        f"data['А']: [bold cyan]{r1}[/bold cyan]\n"
        f"Пустой список []: [bold cyan]{r2}[/bold cyan]\n"
        f"Список: [bold cyan]{r3}[/bold cyan]\n"
        f"Список: [bold cyan]{r4}[/bold cyan]"
    )
    console.print(Panel(text, title="Лабораторная работа №7 — Задание 1"))


def task_7_2() -> None:
    """Лабораторная работа №7, задание 2: Общая сводка по объектам и средние по столбцам."""
    matrix = [vals for vals in DATA.values() if len(vals) > 0]
    sum_res = summary(DATA, THRESHOLD)
    cols_res = col_avg(matrix)
    empty_cols = col_avg([])
    empty_sum = summary({}, THRESHOLD)

    text = (
        f"Матрица непустых серий: {matrix}\n"
        f"[bold green]Сводка summary(data, 4):[/bold green]\n{sum_res}\n\n"
        f"[bold cyan]Среднее по столбцам col_avg(matrix):[/bold cyan] {cols_res}\n"
        f"[dim]Проверка col_avg([]): {empty_cols}[/dim]\n"
        f"[dim]Проверка summary({{}}, 4): {empty_sum}[/dim]"
    )
    console.print(Panel(text, title="Лабораторная работа №7 — Задание 2"))
