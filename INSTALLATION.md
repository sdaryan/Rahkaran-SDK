# راهنمای نصب Rahkaran SDK
# Rahkaran SDK Installation Guide

**[فارسی](#-راهنمای-نصب-فارسی) | [English](#-installation-guide-english)**

---

## 🇮🇷 راهنمای نصب فارسی

### پیش‌نیازها

- **Python 3.8** یا بالاتر
- **pip** (مدیر بسته Python)
- اتصال اینترنت
- دسترسی به instance راهکاران

### گام‌های نصب

#### ۱. نصب از GitHub

```bash
pip install git+https://github.com/yourusername/rahkaran-sdk.git
```

#### ۲. نصب وابستگی‌ها

```bash
# روش اول: نصب تمام وابستگی‌ها
pip install -r requirements.txt

# روش دوم: نصب تنها وابستگی‌های اساسی
pip install requests pydantic
```

#### ۳. تایید نصب

```bash
python -c "from rahkaran_sdk import RahkaranClient; print('✓ نصب موفق')"
```

---

### متغیرهای محیط (اختیاری)

برای راحتی، می‌توانید متغیرهای محیط تنظیم کنید:

```bash
# Linux / macOS
export RAHKARAN_URL="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX"
export RAHKARAN_USERNAME="your_username"
export RAHKARAN_PASSWORD="your_password"

# Windows (PowerShell)
$env:RAHKARAN_URL="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX"
$env:RAHKARAN_USERNAME="your_username"
$env:RAHKARAN_PASSWORD="your_password"
```

سپس در کد:

```python
import os
from rahkaran_sdk import RahkaranClient

client = RahkaranClient(
    base_url=os.getenv("RAHKARAN_URL"),
    username=os.getenv("RAHKARAN_USERNAME"),
    password=os.getenv("RAHKARAN_PASSWORD")
)
```

---

### تنظیمات برای محیط‌های مختلف

#### ۱. محیط محلی (On-Premise)

```python
from rahkaran_sdk import RahkaranClient

client = RahkaranClient(
    base_url="http://192.168.1.100/rahkaran/api",
    username="admin",
    password="password",
    verify_ssl=False  # ⚠️ تنها برای محیط محلی
)
```

#### ۲. محیط ابری (Cloud)

```python
client = RahkaranClient(
    base_url="https://your-company.rahkaran.ir/sgXg/xXXXXXXXX",
    username="user@company.com",
    password="secure_password",
    verify_ssl=True
)
```

#### ۳. استفاده از Proxy

```python
proxies = {
    "http": "http://proxy.company.com:8080",
    "https": "https://proxy.company.com:8080",
}

client = RahkaranClient(
    base_url="...",
    username="...",
    password="..."
)
client.session.proxies.update(proxies)
```

---

### حل مشکلات نصب

#### مشکل: `ModuleNotFoundError: No module named 'requests'`

```bash
pip install requests
```

#### مشکل: `SSL: CERTIFICATE_VERIFY_FAILED`

```python
# برای محیط توسعه فقط
client = RahkaranClient(
    base_url="...",
    username="...",
    password="...",
    verify_ssl=False
)
```

#### مشکل: خطای احراز هویت

```bash
# بررسی اطلاعات ورود
# 1. نام کاربری و رمز عبور را دوباره بررسی کنید
# 2. مطمئن شوید دسترسی کافی دارید
# 3. لاگ‌های سرور را بررسی کنید
```

---

### نصب برای توسعه

اگر می‌خواهید روی SDK کار کنید:

```bash
# Clone repository
git clone https://github.com/yourusername/rahkaran-sdk.git
cd rahkaran-sdk

# ایجاد virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# یا
venv\Scripts\activate  # Windows

# نصب در حالت development
pip install -e .
pip install -r requirements.txt

# نصب تست‌ها
pip install pytest pytest-cov
```

---

### Docker

اگر از Docker استفاده می‌کنید:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install git+https://github.com/yourusername/rahkaran-sdk.git

COPY . .

CMD ["python", "main.py"]
```

```bash
docker build -t rahkaran-app .
docker run --env RAHKARAN_URL="..." --env RAHKARAN_USERNAME="..." rahkaran-app
```

---

## 🇬🇧 Installation Guide (English)

### Prerequisites

- **Python 3.8** or higher
- **pip** (Python package manager)
- Internet connection
- Access to Rahkaran instance

### Installation Steps

#### 1. Install from GitHub

```bash
pip install git+https://github.com/yourusername/rahkaran-sdk.git
```

#### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

#### 3. Verify Installation

```bash
python -c "from rahkaran_sdk import RahkaranClient; print('✓ Installation successful')"
```

---

### Environment Variables

```bash
export RAHKARAN_URL="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX"
export RAHKARAN_USERNAME="your_username"
export RAHKARAN_PASSWORD="your_password"
```

Usage in code:

```python
import os
from rahkaran_sdk import RahkaranClient

client = RahkaranClient(
    base_url=os.getenv("RAHKARAN_URL"),
    username=os.getenv("RAHKARAN_USERNAME"),
    password=os.getenv("RAHKARAN_PASSWORD")
)
```

---

### Setup for Different Environments

#### On-Premise

```python
client = RahkaranClient(
    base_url="http://192.168.1.100/rahkaran/api",
    username="admin",
    password="password",
    verify_ssl=False
)
```

#### Cloud

```python
client = RahkaranClient(
    base_url="https://your-company.rahkaran.ir/sgXg/xXXXXXXXX",
    username="user@company.com",
    password="secure_password"
)
```

---

### Development Setup

```bash
git clone https://github.com/yourusername/rahkaran-sdk.git
cd rahkaran-sdk

python -m venv venv
source venv/bin/activate

pip install -e .
pip install -r requirements.txt
pip install pytest pytest-cov
```

---

### Docker Setup

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && \
    pip install git+https://github.com/yourusername/rahkaran-sdk.git
COPY . .
CMD ["python", "main.py"]
```

---

### Troubleshooting

| Error | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'requests'` | `pip install requests` |
| `SSL: CERTIFICATE_VERIFY_FAILED` | Use `verify_ssl=False` for development |
| Authentication error | Verify credentials and user permissions |
| Connection timeout | Check network and increase timeout value |

