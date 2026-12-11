# مشارکت در پروژه | Contributing

[🇬🇧 English](#english-version) | [🇮🇷 فارسی](#فارسی-version)

---

## فارسی Version

### خوش‌آمدید 👋

ما از مشارکت شما در بهبود SDK راهکاران استقبال می‌کنیم! این سند راهنمای شما برای مشارکت مؤثر است.

### چگونه شروع کنیم

#### ۱. Fork کردن و Clone

```bash
# Fork پروژه را از GitHub clone کنید
git clone https://github.com/YOUR_USERNAME/rahkaran-sdk-optimized.git
cd rahkaran-sdk-optimized

# Remote اصلی را اضافه کنید
git remote add upstream https://github.com/original-owner/rahkaran-sdk-optimized.git
```

#### ۲. تنظیم محیط توسعه

```bash
# محیط مجازی Python ایجاد کنید
python3 -m venv venv
source venv/bin/activate  # روی Windows: venv\Scripts\activate

# وابستگی‌های توسعه را نصب کنید
pip install -e ".[dev]"
```

#### ۳. شاخه جدید ایجاد کنید

```bash
git checkout -b feature/your-feature-name
# یا برای bugfix:
git checkout -b bugfix/issue-description
```

### معیارهای کد

#### نام‌گذاری شاخه‌ها
- `feature/description` - برای ویژگی‌های جدید
- `bugfix/description` - برای رفع مشکلات
- `docs/description` - برای بهبود مستندات
- `test/description` - برای افزودن تست‌ها

#### استایل کد

ما از PEP 8 پیروی می‌کنیم:

```python
# ✓ صحیح
def get_customer(customer_id: int) -> Customer:
    """دریافت مشتری بر اساس ID"""
    result = self._request("GET", f"/customers/{customer_id}")
    return result

# ✗ نادرست
def getCustomer(cid):
    result=self._request("GET",f"/customers/{cid}")
    return result
```

#### نظرات و Docstrings

```python
def calculate_total(items: List[Item]) -> float:
    """
    محاسبه کل قیمت آیتم‌ها
    
    Calculate total price of items
    
    Args:
        items (List[Item]): لیست آیتم‌ها | List of items
        
    Returns:
        float: کل قیمت | Total price
        
    Example:
        >>> items = [Item(price=100), Item(price=200)]
        >>> calculate_total(items)
        300
    """
    return sum(item.price for item in items)
```

### تست‌نویسی

هر ویژگی یا رفع باید با تست همراه باشد:

```bash
# اجرای تست‌ها
pytest

# تست‌های خاص
pytest tests/test_client.py::TestRahkaranClientMethods::test_get_retail_shops

# با coverage report
pytest --cov=rahkaran_sdk
```

#### مثال تست

```python
import unittest
from unittest.mock import patch
from rahkaran_sdk import RahkaranClient

class TestNewFeature(unittest.TestCase):
    
    def setUp(self):
        self.client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
    
    @patch.object(RahkaranClient, '_request')
    def test_new_feature(self, mock_request):
        """تست ویژگی جدید"""
        mock_request.return_value = {"result": "success"}
        
        result = self.client.new_feature()
        self.assertEqual(result, {"result": "success"})
```

### درخواست‌های Pull (PRs)

#### مراحل ارسال PR

1. **تست محلی**
   ```bash
   pytest
   ```

2. **Commit و Push**
   ```bash
   git add .
   git commit -m "feature: توصیف مختصر"
   git push origin feature/your-feature-name
   ```

3. **ایجاد PR**
   - عنوان واضح و مختصر (کمتر از ۷۰ کاراکتر)
   - توصیف کامل تغییرات
   - اشاره به issue مرتبط (اگر وجود دارد)

#### الگوی پیام Commit

```
<نوع>: <توصیف مختصر>

<توصیف تفصیلی>

Fixes #<issue-number> (اگر مربوط به issue باشد)
```

**انواع:**
- `feat:` - ویژگی جدید
- `fix:` - رفع مشکل
- `docs:` - تغییرات مستندات
- `test:` - افزودن یا بهبود تست‌ها
- `refactor:` - تغییر کد بدون تغییر عملکرد
- `style:` - تغییرات استایل (فاصله، نام‌گذاری)
- `perf:` - بهبود عملکرد

**مثال‌ها:**
```
feat: افزودن API voucher

- پیاده‌سازی get_vouchers
- پیاده‌سازی apply_voucher
- افزودن تست‌های جدید

Fixes #42
```

```
fix: رفع خطای authentication retry

- بررسی صحیح وضعیت پاسخ
- افزودن logging بیشتر
- رفع race condition
```

### مستندات

- مستندات باید **دوزبانه** (فارسی + انگلیسی) باشند
- از Markdown استفاده کنید
- مثال‌های عملی اضافه کنید
- لیست‌های بزرگ را سازمان‌دهی کنید

### فرآیند بررسی

۱. **خودکار (Automated)**
   - آزمایش‌های خودکار اجرا می‌شوند
   - Linter بررسی کد را انجام می‌دهد
   - Coverage report تهیه می‌شود

۲. **دستی (Manual)**
   - حداقل ۲ reviewer تایید می‌کند
   - کد مختارانه بررسی می‌شود
   - نظرات و پیشنهادات داده می‌شود

### مشکلات و سؤالات

- **سؤال**: صفحه Discussions را ببینید
- **مشکل**: صفحه Issues را ببینید
- **ایده**: Discussion جدید ایجاد کنید

---

## English Version

### Welcome 👋

We welcome your contributions to improve the Rahkaran SDK! This document is your guide for effective collaboration.

### Getting Started

#### 1. Fork and Clone

```bash
# Clone the forked repository
git clone https://github.com/YOUR_USERNAME/rahkaran-sdk-optimized.git
cd rahkaran-sdk-optimized

# Add the original remote
git remote add upstream https://github.com/original-owner/rahkaran-sdk-optimized.git
```

#### 2. Set Up Development Environment

```bash
# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -e ".[dev]"
```

#### 3. Create a New Branch

```bash
git checkout -b feature/your-feature-name
# or for bugfix:
git checkout -b bugfix/issue-description
```

### Code Standards

#### Branch Naming
- `feature/description` - for new features
- `bugfix/description` - for bug fixes
- `docs/description` - for documentation improvements
- `test/description` - for adding tests

#### Code Style

We follow PEP 8:

```python
# ✓ Correct
def get_customer(customer_id: int) -> Customer:
    """Retrieve customer by ID"""
    result = self._request("GET", f"/customers/{customer_id}")
    return result

# ✗ Incorrect
def getCustomer(cid):
    result=self._request("GET",f"/customers/{cid}")
    return result
```

#### Comments and Docstrings

```python
def calculate_total(items: List[Item]) -> float:
    """
    Calculate total price of items
    
    Args:
        items (List[Item]): List of items
        
    Returns:
        float: Total price
        
    Example:
        >>> items = [Item(price=100), Item(price=200)]
        >>> calculate_total(items)
        300
    """
    return sum(item.price for item in items)
```

### Testing

Every feature or fix must include tests:

```bash
# Run all tests
pytest

# Run specific test
pytest tests/test_client.py::TestRahkaranClientMethods::test_get_retail_shops

# With coverage report
pytest --cov=rahkaran_sdk
```

#### Test Example

```python
import unittest
from unittest.mock import patch
from rahkaran_sdk import RahkaranClient

class TestNewFeature(unittest.TestCase):
    
    def setUp(self):
        self.client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
    
    @patch.object(RahkaranClient, '_request')
    def test_new_feature(self, mock_request):
        """Test the new feature"""
        mock_request.return_value = {"result": "success"}
        
        result = self.client.new_feature()
        self.assertEqual(result, {"result": "success"})
```

### Pull Requests

#### Submission Steps

1. **Test Locally**
   ```bash
   pytest
   ```

2. **Commit and Push**
   ```bash
   git add .
   git commit -m "feature: brief description"
   git push origin feature/your-feature-name
   ```

3. **Create PR**
   - Clear and concise title (less than 70 characters)
   - Complete description of changes
   - Reference related issues

#### Commit Message Pattern

```
<type>: <brief description>

<detailed description>

Fixes #<issue-number> (if applicable)
```

**Types:**
- `feat:` - new feature
- `fix:` - bug fix
- `docs:` - documentation changes
- `test:` - adding or improving tests
- `refactor:` - code changes without functional changes
- `style:` - style changes (spacing, naming)
- `perf:` - performance improvements

**Examples:**
```
feat: add voucher API

- implement get_vouchers
- implement apply_voucher
- add new tests

Fixes #42
```

```
fix: resolve authentication retry error

- check response status correctly
- add more logging
- fix race condition
```

### Documentation

- Documentation must be **bilingual** (Persian + English)
- Use Markdown format
- Include practical examples
- Organize large lists

### Review Process

1. **Automated**
   - Tests run automatically
   - Linter checks code
   - Coverage report generated

2. **Manual**
   - At least 2 reviewers approve
   - Code is carefully reviewed
   - Feedback and suggestions provided

### Issues and Questions

- **Question**: Check Discussions page
- **Bug**: Open an issue
- **Idea**: Start a Discussion

---

## لیسنس | License

بر اساس Creative Commons - By maintaining contributions, you agree to license them under the same terms.

**متشکریم از مشارکت شما!** | **Thank you for contributing!**
