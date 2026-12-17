from fastapi import FastAPI, HTTPException, status
from waikikiphone.models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to WaikikiPhone"

products = [
    Product(id=1, name="WaikikiPhone Duo", description="The largest WaikikiPhone display ever", price=1999, quantity=500), 
    Product(id=2, name="WaikikiPhone 18 Pro", description="WaikikiPhone 18 Pro is purpose-built for unprecedented performance", price=1199, quantity=500),
    Product(id=3, name="WaikikiPhone Air", description="Incredibly light and thin", price=1099, quantity=500),
    Product(id=4, name="WaikikiPhone 17", description="Designed with contoured edges, thinner borders, and durable materials", price=899, quantity=500)
]

@app.get("/products")
def get_all_products():
    return products

@app.get("/products/{id}")
def get_product_by_id(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            return products[i]
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products", status_code=status.HTTP_201_CREATED)
def add_product(product: Product):
    products.append(product)
    return "Product successfully created"

# @app.put("/products/{id}")
# def update_product(id: int, product: Product):
#     for i in range (len(products)):
#         if products[i].id == id:
#             products[i] = product
#             return f'Product {id} successfully updated'
#     raise HTTPException(status_code=404, detail="Product not found")

@app.delete("/products/{id}")
def delete_product(id: int):
    for i in range (len(products)):
        if products[i].id == id:
            products.pop(i)
            return f'Product {id} successfully removed'
    raise HTTPException(status_code=404, detail="Product not found")