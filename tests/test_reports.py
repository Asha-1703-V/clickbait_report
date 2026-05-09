import pytest
from reports import generate_clickbait, REPORTS
from utils import read_csv_files

def test_clickbait_filtering(sample_csv):
    rows = read_csv_files([sample_csv])
    result = generate_clickbait(rows)
    assert len(result) == 3
    # Сортировка по убыванию ctr
    ctrs = [float(r['ctr']) for r in result]
    assert ctrs == sorted(ctrs, reverse=True)
    titles = [r['title'] for r in result]
    assert titles == ['Видео 3', 'Видео 1', 'Видео 4']

def test_no_matching_rows():
    """Если нет подходящих видео, возвращается пустой список"""
    rows = [
        {'title': 'A', 'ctr': '10', 'retention_rate': '50'},
        {'title': 'B', 'ctr': '20', 'retention_rate': '90'},
    ]
    result = generate_clickbait(rows)
    assert result == []

def test_invalid_data():
    """Некорректные значения вызывают ошибку"""
    rows = [{'title': 'X', 'ctr': 'abc', 'retention_rate': '20'}]
    with pytest.raises(ValueError):
        generate_clickbait(rows)

def test_report_registry():
    """Проверяем, что clickbait присутствует в реестре"""
    assert 'clickbait' in REPORTS
    assert callable(REPORTS['clickbait'])

def test_missing_file():
    """Проверяем, что при отсутствии файла выбрасывается исключение"""
    with pytest.raises(FileNotFoundError):
        read_csv_files(['nonexistent.csv'])