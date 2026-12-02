import os

import matplotlib.pyplot as plt
import pandas as pd

os.makedirs("images", exist_ok=True)


def save_chart(name):
    plt.tight_layout()
    plt.savefig(f"images/{name}.png", dpi=150)
    plt.close()


df = pd.read_csv("data/train.csv")

print("Размер таблицы (строк, столбцов):", df.shape)
print("Столбцы:", df.columns.tolist())
print("Пропуски по столбцам:")
print(df.isna().sum())
print("Полных дубликатов строк:", df.duplicated().sum())

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Delivery Days"] = (df["Ship Date"] - df["Order Date"]).dt.days

total_sales = df["Sales"].sum()
print(f"\nОбщая выручка за весь период: {total_sales:,.0f} $")
print("Число заказов (уникальных Order ID):", df["Order ID"].nunique())



sales_by_year = df.groupby("Year")["Sales"].sum()
print("\n--- Выручка по годам ---")
print(sales_by_year.round(0))

growth = sales_by_year.pct_change() * 100
print("Рост к предыдущему году, %:")
print(growth.round(1))

plt.figure(figsize=(8, 5))
plt.bar(sales_by_year.index, sales_by_year.values)
plt.title("Выручка по годам")
plt.xlabel("Год")
plt.ylabel("Выручка, $")
plt.xticks(sales_by_year.index)
save_chart("sales_by_year")



sales_by_category = (
    df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
)
category_share = sales_by_category / total_sales * 100
print("\n--- Выручка по категориям ---")
print(sales_by_category.round(0))
print("Доля категории в общей выручке, %:")
print(category_share.round(1))

plt.figure(figsize=(8, 5))
plt.bar(sales_by_category.index, sales_by_category.values)
plt.title("Выручка по категориям")
plt.xlabel("Категория")
plt.ylabel("Выручка, $")
save_chart("sales_by_category")



top_sub = (
    df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10)
)
print("\n--- Топ-10 подкатегорий по выручке ---")
print(top_sub.round(0))
print("Доля топ-3 подкатегорий в общей выручке, %:",
      round(top_sub.head(3).sum() / total_sales * 100, 1))

plt.figure(figsize=(9, 5))
plt.barh(top_sub.index, top_sub.values)
plt.gca().invert_yaxis()
plt.title("Топ-10 подкатегорий по выручке")
plt.xlabel("Выручка, $")
save_chart("top_subcategories")


sales_by_month = df.groupby("Month")["Sales"].sum()
print("\n--- Выручка по месяцам (все годы вместе) ---")
print(sales_by_month.round(0))
print("Самый сильный месяц:", sales_by_month.idxmax(),
      "| самый слабый:", sales_by_month.idxmin())

plt.figure(figsize=(9, 5))
plt.plot(sales_by_month.index, sales_by_month.values, marker="o")
plt.title("Выручка по месяцам (сумма за все годы)")
plt.xlabel("Месяц")
plt.ylabel("Выручка, $")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
save_chart("sales_by_month")



sales_by_region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\n--- Выручка по регионам ---")
print(sales_by_region.round(0))
print("Доля региона, %:")
print((sales_by_region / total_sales * 100).round(1))

plt.figure(figsize=(8, 5))
plt.bar(sales_by_region.index, sales_by_region.values)
plt.title("Выручка по регионам")
plt.xlabel("Регион")
plt.ylabel("Выручка, $")
save_chart("sales_by_region")

top_states = df.groupby("State")["Sales"].sum().sort_values(ascending=False).head(10)
print("\n--- Топ-10 штатов по выручке ---")
print(top_states.round(0))

plt.figure(figsize=(9, 5))
plt.barh(top_states.index, top_states.values)
plt.gca().invert_yaxis()
plt.title("Топ-10 штатов по выручке")
plt.xlabel("Выручка, $")
save_chart("top_states")



sales_by_segment = df.groupby("Segment")["Sales"].sum().sort_values(ascending=False)
print("\n--- Выручка по сегментам ---")
print(sales_by_segment.round(0))
print("Доля сегмента, %:")
print((sales_by_segment / total_sales * 100).round(1))

plt.figure(figsize=(8, 5))
plt.bar(sales_by_segment.index, sales_by_segment.values)
plt.title("Выручка по сегментам клиентов")
plt.xlabel("Сегмент")
plt.ylabel("Выручка, $")
save_chart("sales_by_segment")


top_customers = (
    df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10)
)
top10_share = top_customers.sum() / total_sales * 100
n_customers = df["Customer ID"].nunique()
print("\n--- Топ-10 клиентов по выручке ---")
print(top_customers.round(0))
print(f"Топ-10 клиентов дают {top10_share:.1f}% выручки "
      f"(всего клиентов: {n_customers})")

plt.figure(figsize=(9, 5))
plt.barh(top_customers.index, top_customers.values)
plt.gca().invert_yaxis()
plt.title("Топ-10 клиентов по выручке")
plt.xlabel("Выручка, $")
save_chart("top_customers")


print("\n--- Доставка ---")
print("Среднее число дней доставки:", round(df["Delivery Days"].mean(), 1))

delivery_by_mode = df.groupby("Ship Mode")["Delivery Days"].mean().sort_values()
orders_by_mode = df.groupby("Ship Mode")["Order ID"].nunique()
print("Среднее число дней по способу доставки:")
print(delivery_by_mode.round(1))
print("Число заказов по способу доставки:")
print(orders_by_mode)

plt.figure(figsize=(8, 5))
plt.bar(delivery_by_mode.index, delivery_by_mode.values)
plt.title("Средняя длительность доставки по способам")
plt.xlabel("Способ доставки")
plt.ylabel("Дней")
save_chart("delivery_by_mode")

print("\nГотово: графики сохранены в папке images/")