# test_my_utils.py
from my_ulits import file_utils, date_utils, list_utils

# Тестируем file_utils
print("=== FILE UTILS ===")
print(file_utils.write_file("test.txt", "Привет, мир!"))
print(file_utils.read_file("test.txt"))

# Тестируем date_utils
print("\n=== DATE UTILS ===")
print(f"Сегодня: {date_utils.get_current_date()}")
print(f"Дней между 2024-01-01 и 2024-12-31: {date_utils.days_between('2024-01-01', '2024-12-31')}")

# Тестируем list_utils
print("\n=== LIST UTILS ===")
test_list = [1, 2, 2, 3, 3, 3, 4, [5, 6]]
print(f"Уникальные: {list_utils.unique([1, 2, 2, 3, 3])}")
print(f"Самый частый: {list_utils.most_frequent([1, 2, 2, 3, 3, 3])}")