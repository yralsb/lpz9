# Функции для работы с файлами
import os
import json

def read_file(filepath):
    """Читает содержимое текстового файла и возвращает строку"""
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        return f"Ошибка: файл {filepath} не найден"
    except Exception as e:
        return f"Ошибка при чтении файла: {e}"

def write_file(filepath, content):
    """Записывает содержимое в текстовый файл"""
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        return f"Успешно записано в {filepath}"
    except Exception as e:
        return f"Ошибка при записи файла: {e}"

def get_file_size(filepath):
    """Возвращает размер файла в байтах"""
    try:
        return os.path.getsize(filepath)
    except FileNotFoundError:
        return None

def save_json(data, filepath):
    """Сохраняет данные в JSON файл"""
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    return f"JSON сохранён в {filepath}"