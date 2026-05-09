def generate_clickbait(rows: list[dict]) -> list[dict]:
    """Сортировка данных для отчёта clickbait"""
    filtered = []
    for row in rows:
        try:
            ctr = float(row['ctr'])
            retention = float(row['retention_rate'])
        except (ValueError, KeyError):
            raise ValueError(f"Некорректные данные в строке: {row}")
        if ctr > 15 and retention < 40:
            filtered.append(row)
    filtered.sort(key=lambda r: float(r['ctr']), reverse=True)
    return filtered

# Реестр отчётов
REPORTS = {
    'clickbait': generate_clickbait,
}