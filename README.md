
### Установка зависимостей


pip install -r requirements.txt


### Настройка базы данных

1. Создайте базу данных:

CREATE DATABASE kaspi_parser;


2. Создайте файл .env:

DATABASE_URL=postgresql://postgres:password@localhost:5432/kaspi_parser
LOG_LEVEL=INFO


3. Создайте таблицы:

python create_tables.py


## Использование

### Настройка

1. Откройте https://kaspi.kz/shop/almaty/
2. Выберите товар
3. Скопируйте URL
4. Создайте файл seed.json

{
  "product_url": "ваш_url_товара"
}


### Запуск парсера

python advanced_parser.py


### Обязательные поля
- Название товара
- Категория
- Минимальная цена
- Максимальная цена
- Рейтинг
- Количество отзывов

### Дополнительные поля
- Характеристики товара (key-value)
- Офферы продавцов (продавец/цена)
- Ссылки на изображения
- Количество продавцов

## Форматы экспорта

### product.json
```json
{
  "kaspi_id": "103661424",
  "title": "Чехол для Apple iPhone 11",
  "category": "Аксессуары",
  "min_price": 990,
  "max_price": 2500,
  "rating": 4.7,
  "reviews_count": 150,
  "seller_count": 12,
  "images": ["url1", "url2"],
  "specifications": {
    "Бренд": "Generic",
    "Материал": "Силикон"
  }
}
```

### offers.jsonl
```jsonl
{"product_id": "103661424", "seller": "Seller 1", "price": 990, "rating": 4.8}
{"product_id": "103661424", "seller": "Seller 2", "price": 1200, "rating": 4.5}
```

## Примеры запросов к БД

```sql
-- Получить все товары
SELECT * FROM products;

-- Получить товар по ID
SELECT * FROM products WHERE kaspi_id = '103661424';

-- Получить товары с рейтингом выше 4.5
SELECT title, rating FROM products WHERE rating > 4.5;
```