from fastapi import FastAPI
import psycopg2
import json
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

# бд
conn = psycopg2.connect(
    database="clothes", #product
    user="postgres",
    password="1234",
    host="localhost",
    port=5432
)

cursor = conn.cursor()


# моделька товара
class Product(BaseModel):
    name: str
    price: int

    type: Optional[str] = None
    categoryId: Optional[str] = None
    categoryName: Optional[str] = None
    description: Optional[str] = None
    brand: Optional[str] = None
    model: Optional[str] = None
    material: Optional[str] = None
    upperMaterial: Optional[str] = None
    soleMaterial: Optional[str] = None
    closure: Optional[str] = None
    purpose: Optional[str] = None
    color: Optional[str] = None
    country: Optional[str] = None
    season: Optional[str] = None
    sizes: Optional[str] = None
    images: Optional[List[str]] = None
    sku: Optional[str] = None
    stock: Optional[int] = None
    isNew: Optional[bool] = None
    inStock: Optional[bool] = None
    isOnSale: Optional[bool] = None
    oldPrice: Optional[int] = None
    discountPercent: Optional[int] = None
    saleName: Optional[str] = None


# добавление товарар
@app.post("/admin/products")
def create_product(product: Product):
    cursor.execute(
        """
        INSERT INTO products (
            type, name, price, category_id, category_name,
            description, brand, model, material,
            upper_material, sole_material, closure, purpose,
            color, country, season, sizes, images,
            sku, stock, is_new, in_stock, is_on_sale,
            old_price, discount_percent, sale_name
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            product.type,
            product.name,
            product.price,
            product.categoryId,
            product.categoryName,
            product.description,
            product.brand,
            product.model,
            product.material,
            product.upperMaterial,
            product.soleMaterial,
            product.closure,
            product.purpose,
            product.color,
            product.country,
            product.season,
            product.sizes,
            json.dumps(product.images),
            product.sku,
            product.stock,
            product.isNew,
            product.inStock,
            product.isOnSale,
            product.oldPrice,
            product.discountPercent,
            product.saleName
        )
    )

    conn.commit()
    return {"message": "Product added"}


# все товары
@app.get("/products")
def get_products():
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()

    products = []
    for row in data:
        products.append({
            "id": row[0],
            "type": row[1],
            "name": row[2],
            "price": row[3],
            "categoryId": row[4],
            "categoryName": row[5],
            "description": row[6],
            "brand": row[7],
            "model": row[8],
            "material": row[9],
            "upperMaterial": row[10],
            "soleMaterial": row[11],
            "closure": row[12],
            "purpose": row[13],
            "color": row[14],
            "country": row[15],
            "season": row[16],
            "sizes": row[17],
            "images": row[18],
            "sku": row[19],
            "stock": row[20],
            "isNew": row[21],
            "inStock": row[22],
            "isOnSale": row[23],
            "oldPrice": row[24],
            "discountPercent": row[25],
            "saleName": row[26],
        })

    return products


# товар по id
@app.get("/products/{id}")
def get_product(id: int):
    cursor.execute("SELECT * FROM products WHERE id = %s", (id,))
    row = cursor.fetchone()

    if not row:
        return {"error": "Not found"}

    return {
        "id": row[0],
        "name": row[2],
        "price": row[3]
    }

@app.get("/")
def read_root():
    return {"status": "Server is running", "docs": "/docs"}

#Удаллллляем товар
@app.delete("/admin/products/{id}")
def delete_product(id: int):
    cursor.execute("DELETE FROM products WHERE id = %s", (id,))
    conn.commit()
    return {"message": "Deleted"}