import csv

def read_csv_files(file_paths: list[str]) -> list[dict]:
    """Объединённый список строк (словарей)"""
    all_rows = []
    for path in file_paths:
        try:
            with open(path, newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                all_rows.extend(list(reader))
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл не найден: {path}")
    return all_rows