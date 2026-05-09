import pytest
import csv

@pytest.fixture
def sample_csv(tmp_path):
    """Создаёт временный CSV-файл с тестовыми данными и возвращает путь"""
    data = [
        ['title', 'ctr', 'retention_rate', 'views', 'likes', 'avg_watch_time'],
        ['Видео 1', '20', '30', '100', '10', '5.0'],
        ['Видео 2', '10', '50', '200', '20', '6.0'],
        ['Видео 3', '25', '25', '300', '30', '4.0'],
        ['Видео 4', '16', '39', '400', '40', '3.0'],
        ['Видео 5', '15.1', '40', '500', '50', '2.0'],
    ]
    file_path = tmp_path / "test.csv"
    with open(file_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(data)
    return str(file_path)