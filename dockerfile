FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

# შეიქმნება ახალი მომხმარებელი და /app ფაილის მფლობელი გახდება. .
RUN useradd safe_user && chown -R safe_user:safe_user /app
USER safe_user # აპლიკაცია root-ის უფლებების მაგიერ, ჩვეულებრივი მომხმარებლის უფლებებით ისარგებლებს.
EXPOSE 5000
CMD ["python", "app.py"]
