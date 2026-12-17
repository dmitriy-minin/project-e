"""Практическое задание 6.
Напишите программу на PySpark: создайте сессию, загрузите CSV-файл с продажами,
отфильтруйте строки с суммой больше 1000 и рассчитайте общую сумму по категориям.
"""

from pathlib import Path
import tempfile
import pandas as pd

# Подготавливаем тестовый CSV-файл с продажами
tmp_dir = Path(tempfile.gettempdir())
csv_path = tmp_dir / "sales_spark_demo.csv"
pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5, 6],
    "category": ["Электроника", "Книги", "Электроника", "Одежда", "Одежда", "Книги"],
    "amount": [2500, 450, 1800, 1200, 800, 1500],
}).to_csv(csv_path, index=False)

try:
    from pyspark.sql import SparkSession
    from pyspark.sql import functions as F

    spark = (
        SparkSession.builder
        .appName("SalesAnalysis")
        .master("local[*]")
        .getOrCreate()
    )
    spark.sparkContext.setLogLevel("ERROR")

    df = spark.read.csv(str(csv_path), header=True, inferSchema=True)
    filtered_df = df.filter(F.col("amount") > 1000)
    result_df = filtered_df.groupBy("category").agg(F.sum("amount").alias("total_amount"))

    print("Результат PySpark (сумма > 1000 по категориям):")
    result_df.show()
    spark.stop()
except Exception as exc:
    print("PySpark установлен, но локальный запуск Spark требует установленной Java (JDK).")
    print(f"Детали: {exc}")
    print("\nЭквивалентный расчет через Pandas для проверки результата:")
    pdf = pd.read_csv(csv_path)
    print(pdf[pdf["amount"] > 1000].groupby("category")["amount"].sum())
