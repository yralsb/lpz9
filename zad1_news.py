# Программа для парсинга новостей с python.org
import requests
from bs4 import BeautifulSoup

# Загружаем страницу
url = 'https://python.org'
response = requests.get(url)

# Проверяем успешность загрузки
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')

    # Ищем заголовки новостей (на сайте python.org они в теге <ul class="list-recent-events menu">)
    news_items = soup.select('.blog-widget li a')

    print("📰 Последние новости Python.org:\n")

    if news_items:
        for i, item in enumerate(news_items, 1):
            title = item.text.strip()
            print(f"{i}. {title}")
    else:
        # Альтернативный способ поиска
        news_items = soup.find_all('a', class_='list-group-item')
        for i, item in enumerate(news_items[:10], 1):
            title = item.text.strip()
            print(f"{i}. {title}")
else:
    print(f"Ошибка загрузки страницы: {response.status_code}")