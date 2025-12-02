from pydantic import BaseModel #type:ignore

# TODO: Create Product model with id, name, price, in_stock

class Product(BaseModel):
    id : int
    name : str
    price : float
    in_stock : bool = True
    
    
input_data = { 
    "id": 102, 
    "name": "Mobile", 
    "price": 500,
    "in_stock": True
}

product = Product(**input_data)

print(product)
    
