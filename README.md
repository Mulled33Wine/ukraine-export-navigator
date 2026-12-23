# Ukraine Export Navigator

Тестовий інструмент українською: допомагає підприємству обрати зовнішній ринок для свого товару.

- `index.html`, `data.js`: перша версія, 12 товарів і близько 170 країн.
- `all-products/`: розширена версія, 972 товарні групи (HS4) і до 220 ринків.
- `data/`, `all-products/data/`: скрипти, якими зібрано дані.

## Запуск

```
python -m http.server 8765 --bind 127.0.0.1
```

Відкрийте http://localhost:8765/ або http://localhost:8765/all-products/

## Перебудова версії «усі товари»

З папки `all-products/data/`: `python -X utf8 build_all.py`, потім `python -X utf8 mkpage.py`.
Потрібні завантажені файли в `cache/` і `law/` (у репозиторії їх немає): `baci.py` готує BACI, `tariffs_all.py` завантажує мита WITS, `ua.py` експорт України з UN Comtrade. Файли сторінки генеруються, тому змінюйте `rules.py`, `build_all.py` або `mkpage.py`.

## Дані

BACI (CEPII, версія 202601, ліцензія Etalab 2.0), WITS / UNCTAD TRAINS, UN Comtrade, Світовий банк. Правові джерела вказано в `all-products/data/rules.py` і на самій сторінці.

Це тестова версія, а не юридична чи фінансова порада. Допуск товару на більшості ринків не перевірено.
