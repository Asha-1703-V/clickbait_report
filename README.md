# Clickbait YouTube Report

CLI-инструмент для анализа кликбейтности видео на YouTube.

## Зависимости

```bash
pip install -r requirements.txt
```

## Запуск

```bash
python main.py --files csv/stats1.csv csv/stats2.csv csv/stats3.csv csv/stats4.csv --report clickbait
```

## Тесты

```bash
python -m pytest tests/
```



### Проверка

![Отработка](screenshots/tests_main.png)

![Тесты пройдены](screenshots/tests_pass1.png)
![Тесты пройдены](screenshots/tests_pass2.png)