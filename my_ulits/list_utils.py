# Функции для работы со списками

def unique(lst):
    """Возвращает список уникальных элементов в исходном порядке"""
    seen = []
    for item in lst:
        if item not in seen:
            seen.append(item)
    return seen

def chunk(lst, size):
    """Разбивает список на подсписки заданного размера"""
    return [lst[i:i + size] for i in range(0, len(lst), size)]

def flatten(lst):
    """Превращает вложенный список в плоский (одномерный)"""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def most_frequent(lst):
    """Возвращает самый частый элемент в списке"""
    if not lst:
        return None
    return max(set(lst), key=lst.count)