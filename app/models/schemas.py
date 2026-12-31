from uuid import UUID
from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, EmailStr, ConfigDict

# --- Receipt & ML Schemas ---

class LineItem(BaseModel):
    description: str
    amount: float
    is_hsa_eligible: Optional[bool] = None
    category: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)

class AnomalyFlag(BaseModel):
    flag_type: str
    description: str
    severity: str = "medium"

    model_config = ConfigDict(from_attributes=True)

class ReceiptAnalysisResponse(BaseModel):
    merchant_name: Optional[str] = None
    transaction_date: Optional[str] = None
    total_amount: Optional[float] = None
    is_hsa_eligible: Optional[bool] = None
    confidence_score: Optional[float] = None
    line_items: List[LineItem] = []
    anomalies: List[AnomalyFlag] = []

    model_config = ConfigDict(from_attributes=True)


# --- Auth & User Schemas ---

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: str = "buyer"

class UserResponse(UserBase):
    id: UUID
    role: str
    is_active: bool
    is_verified: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[UUID] = None


# --- Storefront Product Schemas ---

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    category: Optional[str] = None
    is_available: bool = True

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# --- Storefront Order Schemas ---

class OrderItemCreate(BaseModel):
    product_id: UUID
    quantity: int = 1

class OrderItemResponse(BaseModel):
    id: UUID
    product_id: UUID
    quantity: int
    unit_price: float

    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]

class OrderResponse(BaseModel):
    id: UUID
    user_id: UUID
    total_amount: float
    status: str
    created_at: datetime
    items: List[OrderItemResponse] = []

    model_config = ConfigDict(from_attributes=True)