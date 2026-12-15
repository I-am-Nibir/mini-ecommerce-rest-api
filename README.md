# Mini E-commerce REST API

A Mini E-commerce REST API built with **Django REST Framework** — categories,
products, token authentication, filtering/searching/ordering, pagination, and
user-specific orders. Optional bonuses included: product reviews & rating,
stock validation, and product image field.

## Tech Stack
- Python, Django 5, Django REST Framework (Token Authentication)
- SQLite database

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo      # demo categories/products/user/order/review
python manage.py runserver
```
Demo user (local only): `demo` / `Demo@12345`

## Authentication
Register, then send the token in every protected request header:
`Authorization: Token <your-token>`

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ -H "Content-Type: application/json" \
  -d '{"username":"alice","email":"a@example.com","password":"Pass@12345"}'
curl -X POST http://127.0.0.1:8000/api/auth/login/ -H "Content-Type: application/json" \
  -d '{"username":"demo","password":"Demo@12345"}'   # -> {"token": "..."}
```
Reads are public; creating/updating/deleting categories, products and reviews
requires a token. Orders always require a token and users only see their own.

## API Endpoints
| Method | Endpoint | Description | Auth |
|---|---|---|---|
| GET/POST | `/api/categories/` | List / create categories | POST: token |
| GET/PUT/PATCH/DELETE | `/api/categories/<id>/` | Category detail / update / delete | write: token |
| GET/POST | `/api/products/` | List / add products | POST: token |
| GET/PUT/PATCH/DELETE | `/api/products/<id>/` | Product detail / update / delete | write: token |
| GET/POST | `/api/orders/` | My orders / create order | token |
| GET | `/api/orders/<id>/` | My single order | token |
| GET/POST/DELETE | `/api/reviews/` | Product reviews & rating (bonus) | write: token |
| POST | `/api/auth/register/` | Register, returns token | public |
| POST | `/api/auth/login/` | Login, returns token | public |

Root aliases also work exactly as in the assignment examples:
`/products/?search=phone`, `/products/?category=1`, `/products/?ordering=price`
(same for `/categories/`, `/orders/`, `/reviews/`).

### Product filtering, searching, ordering, pagination
- `?search=phone` — search by name/description
- `?category=1` — filter by category id (or name, e.g. `?category=Phones`)
- `?min_price=1000&max_price=5000`, `?price=499.00` — filter by price
- `?ordering=price` / `?ordering=-price` — order by price (also stock, name, created_at)
- `?in_stock=true`, `?page=2` — pagination, 5 items per page (`count/next/previous/results`)

### Example: create an order
```bash
curl -X POST http://127.0.0.1:8000/api/orders/ \
  -H "Authorization: Token <your-token>" -H "Content-Type: application/json" \
  -d '{"product": 1, "quantity": 2}'
# 201 -> {"id":1,"user":"demo","product":1,"product_name":"Nova X5 Phone",
#         "quantity":2,"total_price":"37998.00","order_date":"..."}
```
Total price is calculated on the server, stock is validated and decremented
atomically; ordering more than the available stock returns `400`.

Status codes: `200` OK, `201` created, `204` deleted, `400` validation error,
`401` unauthenticated write/order access, `404` not found (including other
users' orders).

## Project Structure
```
mini-ecommerce-rest-api/
├── config/            # settings, root URLs
├── shop/
│   ├── models.py      # Category, Product, Order, Review
│   ├── serializers.py
│   ├── views.py       # ModelViewSets + register
│   ├── urls.py        # DefaultRouter + auth routes
│   ├── tests.py
│   └── management/commands/seed_demo.py
├── docs/api-test-evidence.md   # genuine captured API responses
├── screenshots/       # browsable-API screenshots
├── requirements.txt
└── README.md
```

## Testing
```bash
python manage.py test shop
```
7 API tests cover category/product CRUD, public-read/protected-write
permissions, search/filter/ordering/pagination, token login/register, order
creation with total + stock decrement, order isolation between users, and
validation/status codes. The API can also be tested in Postman or the DRF
browsable API at `http://127.0.0.1:8000/api/products/`; genuine captured
responses are in `docs/api-test-evidence.md` and `screenshots/`.
