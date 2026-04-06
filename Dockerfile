FROM python:3.10-slim

# Нужен для работы CatBoost
RUN apt-get update && apt-get install -y libgomp1 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Сначала копируем зависимости
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем всё остальное (папки src, models, tests)
COPY . .

EXPOSE 8000

# Запуск сервера
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]