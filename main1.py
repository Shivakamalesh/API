from fastapi import FastAPI

app=FastAPI();

products=[
    {"id":1,"name":"Laptop","price":50000},
    {"id":2,"name":"Phone","price":20000}
]

@app.get("/")
def get_products():
    return products

@app.get("/products/{product_id}")
def get_product(product_id:int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error":"Product not found"}

@app.post("/products")
def add_product(product:dict):
    products.append(product)
    return {"message":"Product added","data": product}