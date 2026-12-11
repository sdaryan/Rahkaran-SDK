# 🚀 Rahkaran SDK

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-rahkaran--sdk-blue?logo=github)](https://github.com/yourusername/rahkaran-sdk)

**[🔗 مستندات فارسی](#-مستندات-فارسی) | [English Documentation](#-english-documentation)**

---

## 📖 مستندات فارسی

### درباره SDK

**Rahkaran SDK** یک کتابخانه حرفه‌ای برای تعامل با سیستم **ERP راهکاران** است که امکانات زیر را فراهم می‌کند:

✨ **ویژگی‌های اصلی:**
- 🔐 احراز هویت امن با نام کاربری/رمز عبور یا کوکی‌های موجود
- 📦 پشتیبانی کامل از API های خرده‌فروشی (ESales)
- 📊 مدیریت صورتحساب‌ها و سفارش‌های فروش
- 👥 مدیریت مشتریان و آدرس‌های تحویل
- 📈 دریافت موجودی و قیمت‌ها
- ⚡ منطق خودکار retry و مدیریت خطا
- 📝 logging جامع برای debugging
- 🔄 مدیریت جلسات خودکار

---

### نصب و راه‌اندازی

#### گام ۱: نصب پکیج

```bash
pip install git+https://github.com/yourusername/rahkaran-sdk.git
```

#### گام ۲: نصب وابستگی‌ها

```bash
pip install -r requirements.txt
```

#### گام ۳: تنظیم متغیرهای محیط

```bash
export RAHKARAN_URL="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX"
export RAHKARAN_USERNAME="your_username"
export RAHKARAN_PASSWORD="your_password"
```

---

### شروع سریع

#### ۱. احراز هویت

```python
from rahkaran_sdk import RahkaranClient

# با نام کاربری و رمز عبور
client = RahkaranClient(
    base_url="https://example.rahkaran.ir/sgXg/xXXXXXXXX",
    username="your_user",
    password="your_password",
    verify_ssl=False  # برای نسخه‌های محلی با گواهی خودامضا
)

# یا با کوکی‌های موجود
client = RahkaranClient(
    base_url="https://example.rahkaran.ir/sgXg/xXXXXXXXX",
    cookies={"sessionId": "..."}
)
```

#### ۲. دریافت اطلاعات پایه

```python
# فروشگاه‌ها
shops = client.get_retail_shops()
print(shops)

# انبارها
warehouses = client.get_warehouses()
for warehouse in warehouses:
    print(f"انبار: {warehouse['name']}")

# تمام محصولات
products = client.get_all_products(store_id=9)
print(f"تعداد محصولات: {len(products)}")

# موجودی محصول
remaining = client.get_remaining(store_id=9, product_id=44)
print(f"موجودی: {remaining['result']['remaining']}")

# قیمت محصول
price = client.get_price(retail_shop_id=6, product_id=44, unit_id=279)
print(f"قیمت: {price['result']['price']}")
```

#### ۳. مدیریت مشتریان

```python
# جستجوی مشتری
customers = client.get_customers(name="علی")
for customer in customers['result']:
    print(f"{customer['firstName']} {customer['lastName']}: {customer['id']}")

# ایجاد مشتری جدید
customer_id = client.ensure_customer(
    national_id="1234567890",
    first_name="علی",
    last_name="علوی",
    mobile="09120000000",
    city="تهران",
    address="خیابان انقلاب، پلاک 123"
)
print(f"مشتری ثبت شد: {customer_id}")

# اضافه کردن آدرس برای مشتری
client.add_customer_address(
    customer_id=customer_id,
    city="تهران",
    address_detail="خیابان ولیعصر، پلاک 456",
    address_name="دفتر"
)
```

#### ۴. ثبت صورتحساب فروش

```python
# دریافت سیاست‌های تسویه
policies = client.get_settlement_policies()
print(policies)

# ثبت فاکتور
result = client.create_sales_invoice(
    customer_id=1,
    store_id=9,
    settlement_policy_id=8,  # نقد
    items=[
        {
            "productId": 44,
            "quantity": 2,
            "unitId": 279,
            "fee": 100000,
        },
        {
            "productId": 45,
            "quantity": 1,
            "unitId": 279,
            "fee": 50000,
        }
    ],
    date="Thursday, 09 July 2020"  # اختیاری
)

if result.get('success'):
    print(f"✓ فاکتور ثبت شد: {result['result']}")
else:
    print(f"✗ خطا: {result.get('error')}")
```

#### ۵. ثبت سفارش فروش

```python
from rahkaran_sdk import RetailSalesOrderBillIssueTime

# ساخت document سفارش
document = RahkaranClient.build_sales_order_document(
    customer_id=1,
    settlement_policy_id=8,
    store_id=6,
    document_pattern_id=1,
    items=[
        {
            "productId": 44,
            "unitId": 279,
            "quantity": 2,
            "storeId": 9,
            "fee": 100000
        }
    ],
    description="سفارش شماره #1234",
    bill_issue_time=RetailSalesOrderBillIssueTime.AFTER_DELIVERY
)

# محاسبه سیاست‌ها
policy_response = client.calculate_sales_order_policies(document)

# ثبت سفارش
response = client.register_sales_order(policy_response or document)
print(response)
```

---

### مثال کامل: فرآیند فروش کامل

```python
from rahkaran_sdk import RahkaranClient

def complete_sale_process():
    # ۱. اتصال
    client = RahkaranClient(
        base_url="https://example.rahkaran.ir/sgXg/xXXXXXXXX",
        username="user",
        password="pass"
    )
    
    # ۲. ایجاد یا یافتن مشتری
    customer_id = client.ensure_customer(
        national_id="1234567890",
        first_name="علی",
        last_name="علوی",
        mobile="09120000000"
    )
    
    # ۳. دریافت محصولات و قیمت‌ها
    products = client.get_all_products(store_id=9)
    
    # ۴. آماده‌سازی آیتم‌های فاکتور
    items = []
    for product in products[:2]:  # دو محصول اول
        items.append({
            "productId": product['id'],
            "quantity": 1,
            "unitId": product['units'][0]['id'],
            "fee": 100000,
        })
    
    # ۵. دریافت سیاست‌های تسویه
    policies = client.get_settlement_policies()
    settlement_id = policies['result'][0]['id']
    
    # ۶. ثبت فاکتور
    invoice_result = client.create_sales_invoice(
        customer_id=customer_id,
        store_id=9,
        settlement_policy_id=settlement_id,
        items=items
    )
    
    if invoice_result.get('success'):
        print(f"✓ فاکتور ثبت شد: {invoice_result['result']}")
    else:
        print(f"✗ خطا: {invoice_result.get('error')}")

# اجرا
if __name__ == "__main__":
    complete_sale_process()
```

---

### مدیریت خطاها

```python
from rahkaran_sdk import (
    RahkaranClient,
    RahkaranAuthError,
    RahkaranServerError,
    RahkaranClientError,
    RahkaranTimeoutError,
    RahkaranNetworkError,
)

try:
    client = RahkaranClient(base_url="...", username="...", password="...")
    products = client.get_all_products(store_id=9)
    
except RahkaranAuthError as e:
    print(f"خطای احراز هویت: {e}")
    # اقدام: دوباره احراز هویت کنید
    
except RahkaranServerError as e:
    print(f"خطای سرور: {e}")
    # اقدام: بعداً دوباره سعی کنید
    
except RahkaranClientError as e:
    print(f"خطای درخواست: {e}")
    # اقدام: درخواست را بررسی کنید
    
except RahkaranTimeoutError as e:
    print(f"خطای timeout: {e}")
    # اقدام: timeout را افزایش دهید
    
except RahkaranNetworkError as e:
    print(f"خطای شبکه: {e}")
    # اقدام: اتصال اینترنت را بررسی کنید
    
except Exception as e:
    print(f"خطای نامشخص: {e}")
```

---

### ورودی و خروجی

#### `create_sales_invoice`

**ورودی:**
```python
{
    "customer_id": int,              # شناسه مشتری
    "store_id": int,                 # شناسه انبار
    "settlement_policy_id": int,     # شناسه سیاست تسویه
    "items": [
        {
            "productId": int,        # شناسه محصول
            "quantity": float,       # تعداد
            "unitId": int,          # شناسه واحد
            "fee": float,           # قیمت واحد
            "storeId": int,         # شناسه انبار (اختیاری)
        }
    ]
}
```

**خروجی:**
```python
{
    "success": bool,                 # موفقیت عملیات
    "result": int,                   # شناسه فاکتور
    "error": str                     # پیام خطا (در صورت وقوع)
}
```

#### `get_all_products`

**ورودی:**
```python
{
    "store_id": int                  # شناسه فروشگاه
}
```

**خروجی:**
```python
[
    {
        "id": int,                   # شناسه محصول
        "name": str,                 # نام محصول
        "code": str,                 # کد محصول
        "units": [
            {
                "id": int,          # شناسه واحد
                "name": str,        # نام واحد
            }
        ],
        "category": str,             # دسته‌بندی
    },
    ...
]
```

---

### logging و Debugging

```python
import logging

# تنظیم logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# اکنون تمام درخواست‌ها log می‌شوند
client = RahkaranClient(base_url="...", username="...", password="...")
```

---

### Advanced Configuration

```python
client = RahkaranClient(
    base_url="https://example.rahkaran.ir/sgXg/xXXXXXXXX",
    username="user",
    password="pass",
    timeout=60,              # timeout برای هر درخواست (ثانیه)
    max_retries=3,          # حداکثر تلاش‌های مجدد
    retry_backoff=2.0,      # ضریب تاخیر بین تلاش‌ها
    verify_ssl=False        # برای محیط‌های توسعه با SSL خودامضا
)
```

---

## 📚 English Documentation

### About SDK

**Rahkaran SDK** is a professional Python library for interacting with the **Rahkaran ERP System**. It provides:

✨ **Key Features:**
- 🔐 Secure authentication with username/password or existing cookies
- 📦 Full support for Retail (ESales) APIs
- 📊 Invoice and sales order management
- 👥 Customer and address management
- 📈 Stock and pricing queries
- ⚡ Automatic retry logic and error handling
- 📝 Comprehensive logging for debugging
- 🔄 Automatic session management

### Quick Start

#### Installation

```bash
pip install git+https://github.com/yourusername/rahkaran-sdk.git
pip install -r requirements.txt
```

#### Basic Usage

```python
from rahkaran_sdk import RahkaranClient

# Initialize client
client = RahkaranClient(
    base_url="https://example.rahkaran.ir/sgXg/xXXXXXXXX",
    username="your_user",
    password="your_password"
)

# Get retail shops
shops = client.get_retail_shops()

# Get all products
products = client.get_all_products(store_id=9)

# Create customer
customer_id = client.ensure_customer(
    national_id="1234567890",
    first_name="Ali",
    last_name="Alavi",
    mobile="09120000000"
)

# Create invoice
invoice = client.create_sales_invoice(
    customer_id=customer_id,
    store_id=9,
    settlement_policy_id=8,
    items=[{
        "productId": 44,
        "quantity": 2,
        "unitId": 279,
        "fee": 100000,
    }]
)

print(f"Invoice created: {invoice['result']}")
```

#### Error Handling

```python
from rahkaran_sdk import (
    RahkaranClient,
    RahkaranAuthError,
    RahkaranServerError,
)

try:
    client = RahkaranClient(...)
except RahkaranAuthError as e:
    print(f"Authentication failed: {e}")
except RahkaranServerError as e:
    print(f"Server error: {e}")
```

---

### API Reference

#### Customer Management

| Method | Description |
|--------|-------------|
| `get_customers()` | Retrieve customer list |
| `create_customer()` | Register new customer |
| `ensure_customer()` | Create customer if not exists |
| `add_customer_address()` | Add address to customer |
| `get_places()` | Get cities/countries |

#### Product & Stock

| Method | Description |
|--------|-------------|
| `get_retail_shops()` | Get retail shops |
| `get_warehouses()` | Get warehouses |
| `get_all_products()` | Get all products (paginated) |
| `get_product()` | Get single product |
| `get_remaining()` | Get product stock |
| `get_price()` | Get product price |

#### Sales

| Method | Description |
|--------|-------------|
| `create_sales_invoice()` | Create sales invoice |
| `register_invoice()` | Register invoice |
| `get_invoice()` | Get single invoice |
| `get_invoices()` | Get customer invoices |
| `register_sales_order()` | Register sales order |
| `calculate_sales_order_policies()` | Calculate order policies |

---

### Input/Output Examples

#### Create Sales Invoice

**Input:**
```python
{
    "customer_id": 1,
    "store_id": 9,
    "settlement_policy_id": 8,
    "items": [
        {
            "productId": 44,
            "quantity": 2,
            "unitId": 279,
            "fee": 100000,
        }
    ]
}
```

**Output:**
```python
{
    "success": True,
    "result": 12345,
    "error": None
}
```

---

### Logging & Debugging

```python
import logging

logging.basicConfig(level=logging.DEBUG)
client = RahkaranClient(...)
# All requests are now logged
```

---

## 📋 Troubleshooting

| Issue | Solution |
|-------|----------|
| SSL Certificate Error | Use `verify_ssl=False` for self-signed certificates |
| Authentication Failed | Check credentials and verify user permissions |
| Timeout Error | Increase `timeout` parameter |
| Connection Error | Check network connectivity and base URL |

---

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙋 Support

For issues and questions:
- 📧 Email: your.email@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/rahkaran-sdk/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/yourusername/rahkaran-sdk/discussions)

---

**Made with ❤️ for the Rahkaran community**
