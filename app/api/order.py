from fastapi import APIRouter, Depends, HTTPException # type: ignore
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.order import Order
from app.models.product import Product
from app.schemas.order import OrderCreate

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


from app.dependencies.auth import get_current_user
from app.models.user import User


@router.post("/")
def create_order(
    order: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    product = db.query(Product).filter(
        Product.id == order.product_id # type: ignore
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if product.stock < order.quantity: # type: ignore
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    total_price = product.price * order.quantity

    new_order = Order(
        user_id=current_user.id,
        product_id=order.product_id, # type: ignore
        quantity=order.quantity,
        total_price=total_price
    )

    product.stock -= order.quantity # type: ignore

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    return new_order

@router.delete("/{order_id}")
def delete_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    db.delete(order)
    db.commit()

    return {"message": "Order deleted"}