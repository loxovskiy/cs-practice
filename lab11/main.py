import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

# Данные для Задания 1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker="o", linestyle="-", linewidth=2)

plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True, linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig(charts / "01_library.png")
plt.close()

# Данные для задания 2
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(courses, students)
ax.bar_label(bars, padding=3)

ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)

plt.tight_layout()
plt.savefig(charts / '02_courses.png')
plt.close()

#Данные для задания 3
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.hist(travel_minutes, bins=6)

plt.title('Время на дорогу до университета')
plt.xlabel('Время, мин')
plt.ylabel('Число студентов')

plt.grid(axi='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig(charts / "03_travel_time.png")
plt.close()