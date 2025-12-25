from pydantic import BaseModel
from typing import Optional, List

# Модель для пользователя (из swagger petstore)
class User(BaseModel):
    id: Optional[int] = 0
    username: str
    firstName: str = ""
    lastName: str = ""
    email: str
    password: str
    phone: str = ""
    userStatus: int = 0

# Модель для заказа в store
class Order(BaseModel):
    id: int
    petId: int
    quantity: int = 1
    shipDate: Optional[str] = None 
    status: str = "placed"  # placed, approved, delivered
    complete: bool = False