# Программа для визуализации погоды
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Данные о погоде за неделю
weather_data = {
    'День': ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'],
    'Температура': [22, 24, 23, 25, 26, 27, 24],
    'Ощущается как': [20, 22, 21, 23, 24, 25, 22],
    'Влажность': [65, 60, 62, 55, 50, 48, 55]
}

# Создаём DataFrame
df = pd.DataFrame(weather_data)
print("📊 Данные о погоде за неделю:")
print(df)
print("\n" + "="*50 + "\n")

# Статистика
print("📈 Статистика температуры:")
print(f"Средняя: {df['Температура'].mean():.1f}°C")
print(f"Максимальная: {df['Температура'].max()}°C")
print(f"Минимальная: {df['Температура'].min()}°C")
print(f"Размах: {df['Температура'].max() - df['Температура'].min()}°C")

# Строим график
plt.figure(figsize=(10, 6))
plt.plot(df['День'], df['Температура'], marker='o', linewidth=2, markersize=8, label='Температура')
plt.plot(df['День'], df['Ощущается как'], marker='s', linewidth=2, markersize=8, label='Ощущается как')

plt.title('🌡️ Температура воздуха за неделю', fontsize=14)
plt.xlabel('День недели', fontsize=12)
plt.ylabel('Температура (°C)', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# Добавляем значения на график
for i, temp in enumerate(df['Температура']):
    plt.annotate(f'{temp}°C', (df['День'][i], temp), textcoords="offset points", xytext=(0, 10), ha='center')

plt.tight_layout()
plt.savefig('weather_chart.png', dpi=100)
plt.show()

print("\n✅ График сохранён как 'weather_chart.png'")