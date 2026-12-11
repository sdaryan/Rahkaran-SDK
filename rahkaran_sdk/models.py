"""
مدل‌های داده SDK راهکاران
Rahkaran SDK Data Models (Pydantic Models)
"""

from pydantic import BaseModel, Field, ConfigDict, field_validator
from pydantic.alias_generators import to_camel
from typing import Optional, List, Dict, Any
from datetime import datetime


class Customer(BaseModel):
    """
    مدل مشتری
    Customer Model
    """
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "first_name": "علی",
                "last_name": "علوی",
                "national_code": "1234567890",
                "mobile": "09120000000",
                "city": "تهران",
                "address": "خیابان انقلاب، پلاک 123"
            }
        }
    )
    id: Optional[int] = Field(None, description="شناسه مشتری | Customer ID")
    first_name: str = Field(..., description="نام | First name")
    last_name: str = Field(..., description="نام خانوادگی | Last name")
    national_code: str = Field(..., description="کد ملی | National code")
    mobile: str = Field(..., description="شماره موبایل | Mobile number")
    email: Optional[str] = Field(None, description="ایمیل | Email")
    city: Optional[str] = Field(None, description="شهر | City")
    address: Optional[str] = Field(None, description="آدرس | Address")
    created_at: Optional[datetime] = Field(None, description="تاریخ ایجاد | Creation date")


class Product(BaseModel):
    """
    مدل محصول
    Product Model
    """
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "id": 44,
                "name": "شیر پاستوریزه شده",
                "code": "MILK001",
                "unit_id": 279,
                "unit_name": "لیتر"
            }
        }
    )
    id: int = Field(..., description="شناسه محصول | Product ID")
    name: str = Field(..., description="نام محصول | Product name")
    code: str = Field(..., description="کد محصول | Product code")
    unit_id: int = Field(..., description="شناسه واحد | Unit ID")
    unit_name: Optional[str] = Field(None, description="نام واحد | Unit name")
    category: Optional[str] = Field(None, description="دسته‌بندی | Category")
    description: Optional[str] = Field(None, description="توضیح | Description")


class InvoiceItem(BaseModel):
    """
    آیتم فاکتور
    Invoice Item Model
    """
    product_id: int = Field(..., description="شناسه محصول | Product ID")
    quantity: float = Field(..., description="تعداد | Quantity")
    unit_id: int = Field(..., description="شناسه واحد | Unit ID")
    fee: float = Field(..., description="قیمت واحد | Unit price")
    store_id: Optional[int] = Field(None, description="شناسه انبار | Store ID")
    policies: List[Dict[str, Any]] = Field(default_factory=list, description="سیاست‌ها | Policies")


class SalesInvoice(BaseModel):
    """
    مدل فاکتور فروش
    Sales Invoice Model
    """
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "customer_id": 1,
                "store_id": 9,
                "settlement_policy_id": 8,
                "items": [
                    {
                        "product_id": 44,
                        "quantity": 2,
                        "unit_id": 279,
                        "fee": 100000,
                        "store_id": 9
                    }
                ],
                "total_price": 200000,
                "total_net_price": 200000
            }
        }
    )
    id: Optional[int] = Field(None, description="شناسه فاکتور | Invoice ID")
    customer_id: int = Field(..., description="شناسه مشتری | Customer ID")
    store_id: int = Field(..., description="شناسه انبار | Store ID")
    settlement_policy_id: int = Field(..., description="شناسه سیاست تسویه | Settlement policy ID")
    items: List[InvoiceItem] = Field(..., description="آیتم‌های فاکتور | Invoice items")
    total_price: float = Field(..., description="قیمت کل | Total price")
    total_net_price: float = Field(..., description="قیمت خالص کل | Total net price")
    date: Optional[str] = Field(None, description="تاریخ | Date")
    currency_id: int = Field(default=1, description="شناسه ارز | Currency ID")
    status: str = Field(default="Draft", description="وضعیت | Status")


class SalesOrder(BaseModel):
    """
    مدل سفارش فروش
    Sales Order Model
    """
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "customer_id": 1,
                "store_id": 6,
                "settlement_policy_id": 8,
                "document_pattern_id": 1,
                "items": []
            }
        }
    )
    id: Optional[int] = Field(None, description="شناسه سفارش | Order ID")
    customer_id: int = Field(..., description="شناسه مشتری | Customer ID")
    store_id: int = Field(..., description="شناسه انبار | Store ID")
    settlement_policy_id: int = Field(..., description="شناسه سیاست تسویه | Settlement policy ID")
    document_pattern_id: int = Field(..., description="شناسه الگو | Document pattern ID")
    items: List[InvoiceItem] = Field(..., description="آیتم‌های سفارش | Order items")
    status: str = Field(default="Registered", description="وضعیت | Status")
    description: Optional[str] = Field(None, description="توضیح | Description")


class Warehouse(BaseModel):
    """
    مدل انبار
    Warehouse Model
    """
    id: int = Field(..., description="شناسه انبار | Warehouse ID")
    name: str = Field(..., description="نام انبار | Warehouse name")
    code: Optional[str] = Field(None, description="کد انبار | Warehouse code")
    location: Optional[str] = Field(None, description="موقعیت | Location")


class SettlementPolicy(BaseModel):
    """
    مدل سیاست تسویه
    Settlement Policy Model
    """
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "id": 8,
                "name": "نقد",
                "description": "پرداخت نقدی"
            }
        }
    )
    id: int = Field(..., description="شناسه سیاست | Policy ID")
    name: str = Field(..., description="نام سیاست | Policy name")
    description: Optional[str] = Field(None, description="توضیح | Description")
