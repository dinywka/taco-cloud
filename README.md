# taco-cloud
Сервис для сборки тако по собственному предпочтению, REST API без фронтенда 
## Стек:
python 3.13, Django 5.2 LTS (зафиксирован осознанно: совместимость с DRF и библиотеками, поддержка до апреля 2028)
## Как запустить:
1. Клонировать репозиторий: 
```bash 
git clone https://github.com/dinywka/taco-cloud 
cd taco-cloud
```
2. Создать и активировать виртуальное окружение: 
```bash
python3.13 -m venv .venv
source .venv/bin/activate
```
3. Установить зависимости: 
```bash
pip install -r requirements.txt
```
4. Запустить сервер: 
```bash
python manage.py runserver
```
5. Запустить тест в другой вкладке терминала: 
```bash
pytest
```
6. После запуска сервера в другой вкладке терминала, сервер при этом не останавливай: 
```bash
curl http://127.0.0.1:8000/health/
``` 
и ожидаемый ответ `{"status": "ok"}`

## API
`GET /health/ → {"status": "ok"}`