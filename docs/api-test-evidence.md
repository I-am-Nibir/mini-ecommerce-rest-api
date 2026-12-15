# API Test Evidence (genuine responses from the running seeded server)

Captured with real HTTP requests against `python manage.py runserver` after `seed_demo`.

### GET /api/categories/
Status: 200
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2,
      "name": "Audio",
      "description": "Headphones and speakers",
      "product_count": 2,
      "created_at": "2026-12-16T04:05:35.432816+06:00"
    },
    {
      "id": 3,
      "name": "Home Appliances",
      "description": "Home devices",
      "product_count": 2,
      "created_at": "2026-12-16T04:05:35.485990+06:00"
    },
    {
      "id": 1,
      "name": "Phones",
      "description": "Smartphones",
      "product_count": 3,
      "created_at": "2026-12-16T04:05:35.379377+06:00"
    }
  ]
}

### GET /products/?search=phone
Status: 200
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 7,
      "name": "Phone Case Shield",
      "description": "Shockproof phone case",
      "price": "499.00",
      "stock": 100,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.825403+06:00"
    },
    {
      "id": 2,
      "name": "Pixel Lite Phone",
      "description": "Budget smartphone with great camera",
      "price": "24999.00",
      "stock": 15,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.576750+06:00"
    },
    {
      "id": 1,
      "name": "Nova X5 Phone",
      "description": "6.5 inch smartphone with 128GB storage",
      "price": "18999.00",
      "stock": 20,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": 5.0,
      "review_count": 1,
      "created_at": "2026-12-16T04:05:35.531165+06:00"
    }
  ]
}

### GET /products/?category=1
Status: 200
{
  "count": 3,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 7,
      "name": "Phone Case Shield",
      "description": "Shockproof phone case",
      "price": "499.00",
      "stock": 100,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.825403+06:00"
    },
    {
      "id": 2,
      "name": "Pixel Lite Phone",
      "description": "Budget smartphone with great camera",
      "price": "24999.00",
      "stock": 15,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.576750+06:00"
    },
    {
      "id": 1,
      "name": "Nova X5 Phone",
      "description": "6.5 inch smartphone with 128GB storage",
      "price": "18999.00",
      "stock": 20,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": 5.0,
      "review_count": 1,
      "created_at": "2026-12-16T04:05:35.531165+06:00"
    }
  ]
}

### GET /products/?ordering=price
Status: 200
{
  "count": 7,
  "next": "http://127.0.0.1:8023/products/?ordering=price&page=2",
  "previous": null,
  "results": [
    {
      "id": 7,
      "name": "Phone Case Shield",
      "description": "Shockproof phone case",
      "price": "499.00",
      "stock": 100,
      "category": 1,
      "category_name": "Phones",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.825403+06:00"
    },
    {
      "id": 3,
      "name": "EchoPods Earbuds",
      "description": "Wireless earbuds with charging case",
      "price": "3499.00",
      "stock": 50,
      "category": 2,
      "category_name": "Audio",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.626527+06:00"
    },
    {
      "id": 4,
      "name": "BoomBox Speaker",
      "description": "Portable bluetooth speaker",
      "price": "4999.00",
      "stock": 30,
      "category": 2,
      "category_name": "Audio",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.679162+06:00"
    },
    {
      "id": 6,
      "name": "Smart Blender",
      "description": "800W blender with glass jar",
      "price": "5999.00",
      "stock": 18,
      "category": 3,
      "category_name": "Home Appliances",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.771701+06:00"
    },
    {
      "id": 5,
      "name": "Air Fryer Pro",
      "description": "5L digital air fryer",
      "price": "8999.00",
      "stock": 12,
      "category": 3,
      "category_name": "Home Appliances",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.725218+06:00"
    }
  ]
}

### GET /api/products/?min_price=3000&max_price=9000
Status: 200
{
  "count": 4,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 6,
      "name": "Smart Blender",
      "description": "800W blender with glass jar",
      "price": "5999.00",
      "stock": 18,
      "category": 3,
      "category_name": "Home Appliances",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.771701+06:00"
    },
    {
      "id": 5,
      "name": "Air Fryer Pro",
      "description": "5L digital air fryer",
      "price": "8999.00",
      "stock": 12,
      "category": 3,
      "category_name": "Home Appliances",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.725218+06:00"
    },
    {
      "id": 4,
      "name": "BoomBox Speaker",
      "description": "Portable bluetooth speaker",
      "price": "4999.00",
      "stock": 30,
      "category": 2,
      "category_name": "Audio",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.679162+06:00"
    },
    {
      "id": 3,
      "name": "EchoPods Earbuds",
      "description": "Wireless earbuds with charging case",
      "price": "3499.00",
      "stock": 50,
      "category": 2,
      "category_name": "Audio",
      "image": null,
      "average_rating": null,
      "review_count": 0,
      "created_at": "2026-12-16T04:05:35.626527+06:00"
    }
  ]
}

### POST /api/auth/login/
Status: 200
{
  "token": "c1a0ff48a9ce72d379f5a294d0667294871b70c4"
}

### POST /api/orders/
Status: 201
{
  "id": 2,
  "user": "demo",
  "product": 3,
  "product_name": "EchoPods Earbuds",
  "quantity": 1,
  "total_price": "3499.00",
  "order_date": "2026-12-16T04:05:46.615705+06:00"
}

### GET /api/orders/
Status: 200
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 2,
      "user": "demo",
      "product": 3,
      "product_name": "EchoPods Earbuds",
      "quantity": 1,
      "total_price": "3499.00",
      "order_date": "2026-12-16T04:05:46.615705+06:00"
    },
    {
      "id": 1,
      "user": "demo",
      "product": 3,
      "product_name": "EchoPods Earbuds",
      "quantity": 2,
      "total_price": "6998.00",
      "order_date": "2026-12-16T04:05:36.403327+06:00"
    }
  ]
}

### GET /api/orders/
Status: 401
{
  "detail": "Authentication credentials were not provided."
}
