"""
📦 Rahkaran SDK - Professional ERP Integration
===============================================

یک SDK جامع و حرفه‌ای برای ادغام سیستم ERP راهکاران

A comprehensive and professional SDK for Rahkaran ERP integration
"""

from .client import RahkaranClient
from .exceptions import (
    RahkaranError,
    RahkaranAuthError,
    RahkaranServerError,
    RahkaranClientError,
    RahkaranNetworkError,
    RahkaranTimeoutError,
)
from .models import (
    SalesInvoice,
    SalesOrder,
    Customer,
    Product,
    Warehouse,
    SettlementPolicy,
)
from .constants import (
    RetailSalesOrderBillIssueTime,
    RetailSalesOrderStatus,
)

__version__ = "1.0.0"
__author__ = "Your Name"
__email__ = "your.email@example.com"
__license__ = "MIT"
__description__ = "Professional SDK for Rahkaran ERP System"

__all__ = [
    "RahkaranClient",
    "RahkaranError",
    "RahkaranAuthError",
    "RahkaranServerError",
    "RahkaranClientError",
    "RahkaranNetworkError",
    "RahkaranTimeoutError",
    "SalesInvoice",
    "SalesOrder",
    "Customer",
    "Product",
    "Warehouse",
    "SettlementPolicy",
    "RetailSalesOrderBillIssueTime",
    "RetailSalesOrderStatus",
]
