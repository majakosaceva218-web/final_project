def calculate_summary(scores_data: dict, threshold: float) -> list[dict]:
    """
    Формирует сводку по баллам испытаний для каждого объекта.
    Не изменяет исходные данные.
    """
    summary = []
    for obj_name, scores in scores_data.items():
        if not scores:
            summary.append({
                'object': obj_name,
                'count': 0,
                'average': None,
                'min': None,
                'max': None,
                'status': 'Нет данных'
            })
        else:
            avg_score = round(sum(scores) / len(scores), 2)
            is_warning = avg_score > threshold
            summary.append({
                'object': obj_name,
                'count': len(scores),
                'average': avg_score,
                'min': min(scores),
                'max': max(scores),
                'status': 'Предупреждение' if is_warning else 'Норма'
            })
    return summary
