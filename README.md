# beauty-sites

Макеты и сайты-визитки для бьюти-мастеров.

- `previews/<slug>/index.html` — макет для клиента. Ссылка: `https://<user>.github.io/beauty-sites/previews/<slug>/`
- `tools/leads.json` — данные клиентов (название, услуги, цены, цвета)
- `tools/gen.py` — собирает макеты из `leads.json`: `python3 tools/gen.py`
- `tools/shot.js` — делает картинки для отправки в Direct в `shots/`: `node tools/shot.js`

Все страницы закрыты от поисковиков (`noindex`, `robots.txt`).
