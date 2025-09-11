from fastapi import HTTPException
from bson.objectid import ObjectId
from bson.errors import InvalidId
from db import products_collection

def find_product_or_404(product_id: str):
    try:
        product_obj_id = ObjectId(product_id)
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid product id format")
    
    product = products_collection.find_one({"_id": product_obj_id})
    if product:
        return {"product": replace_product_id(product)}
    
    raise HTTPException(status_code=404, detail="Product not found")

    return product

def replace_product_id(prod):
    prod["id"] = str(prod["_id"])
    del prod["_id"]
    return prod

def replace_user_id(user):
    user["id"] = str(user["_id"])
    del user["_id"]
    return user

def replace_cart_id(cart):
    cart["id"] = str(cart["_id"])
    del cart["_id"]
    return cart