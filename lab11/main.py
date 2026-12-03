import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# Данные для Задания 1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

# Создание фигуры и построение линейного графика с маркерами
plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker="o", linestyle="-", linewidth=2)

# Оформление: заголовок, подписи осей и сетка
plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True, linestyle="--", alpha=0.7)

# Сохранение графика в PNG
plt.tight_layout()
plt.savefig(charts / "01_library.png")
plt.close()