from .calculations import calculate_summary


def warning_generator(scores_data: dict, threshold: float):
    summary = calculate_summary(scores_data, threshold)
    for item in summary:
        if item['status'] == 'Предупреждение':
            yield item['object'], item['average']
