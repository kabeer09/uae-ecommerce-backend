from pydantic import BaseModel




class OrderCreate(BaseModel):
    product_id: int
    quantity: int

class OrderResponse(BaseModel):
    id : int
    user_id:int
    product_id: int
    quantity:int
    total_price:float

    class config:
        from_attributes = True
        