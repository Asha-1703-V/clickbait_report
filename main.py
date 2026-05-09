import argparse
import sys
from tabulate import tabulate
from utils import read_csv_files
from reports import REPORTS

def main():
    parser = argparse.ArgumentParser(description='Генератор отчётов')
    parser.add_argument('--files', nargs='+', required=True, help='Пути к CSV-файлам')
    parser.add_argument('--report', required=True, choices=list(REPORTS.keys()), help='Тип отчёта')
    args = parser.parse_args()

    try:
        rows = read_csv_files(args.files)
    except (FileNotFoundError, ValueError) as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)

    report_func = REPORTS[args.report]
    result = report_func(rows)

    if not result:
        print("Нет данных, удовлетворяющих условиям.")
        return

    # Вывод таблицы
    table = []
    for row in result:
        table.append([row['title'], row['ctr'], row['retention_rate']])
    headers = ['title', 'ctr', 'retention_rate']
    print(tabulate(table, headers=headers, tablefmt='grid'))

if __name__ == '__main__':
    main()