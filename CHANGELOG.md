# تغییرات | Changelog

[🇬🇧 English](#english-version) | [🇮🇷 فارسی](#فارسی-version)

---

## فارسی Version

تمام تغییرات قابل توجه در این پروژه در این فایل مستند می‌شود.

### فرمت

این پروژه از [Semantic Versioning](https://semver.org/lang/fa/) پیروی می‌کند.

**نسخه‌ها**: MAJOR.MINOR.PATCH
- **MAJOR**: تغییرات ناسازگار (breaking changes)
- **MINOR**: ویژگی‌های جدید (backward compatible)
- **PATCH**: رفع‌های اشکال (backward compatible)

---

## [۱.۲.۰] - ۱۴۰۵-۱۰-۱۵

### اضافه شده 🎉

- **API بوچر/Voucher**
  - `get_vouchers()` - دریافت لیست بوچرها
  - `apply_voucher()` - اعمال بوچر به فاکتور
  - `create_voucher()` - ایجاد بوچر جدید

- **بهبود مدیریت خطا**
  - `RahkaranNetworkError` برای خطاهای شبکه
  - `RahkaranTimeoutError` برای timeout‌ها
  - بهتر شدن پیام‌های خطا با جزئیات بیشتر

- **مستندات**
  - مثال `04_error_handling.py`
  - مثال `05_sales_order.py`
  - راهنمای CONTRIBUTING.md

### بهبود ✨

- بهتر شدن عملکرد retry logic با exponential backoff
- افزودن logging جامع‌تر
- بهبود handling SSL/TLS برای انتشارات شخصی (on-premise)
- بهتر شدن type hints در تمام متدها

### تغییرات نقطه‌گیری ⚠️

- `RahkaranError` حالا base class برای تمام exception‌هاست
- متغیر `base_url` خودکار slash انتهایی را حذف می‌کند

### رفع شده 🐛

- رفع مشکل اتصال مجدد در صورت timeout
- رفع مشکل decode کردن response‌های خالی
- رفع مشکل cookie management در session‌های طولانی

### حذف شده 📦

- حذف پشتیبانی برای Python 3.7 (Python 3.8+ الزامی است)
- حذف `auth_compat.py` و استفاده از روش‌های native

---

## [۱.۱.۰] - ۱۴۰۵-۰۹-۲۰

### اضافه شده 🎉

- **Pydantic Models**
  - `Customer` - مدل مشتری
  - `Product` - مدل محصول
  - `Invoice` - مدل فاکتور
  - `SalesOrder` - مدل سفارش فروش

- **Constants و Enums**
  - `RetailSalesOrderStatus` - وضعیت‌های سفارش
  - `RetailSalesOrderBillIssueTime` - زمان‌های صدور صورتحساب
  - `DateFormat` - فرمت‌های تاریخ

- **متدهای جدید**
  - `ensure_customer()` - ایجاد یا دریافت مشتری
  - `get_products()` - دریافت محصولات پیشرفته
  - `build_sales_order_document()` - ساخت document سفارش

### بهبود ✨

- بهبود سازمان کد و modularity
- افزودن type hints کامل
- بهبود مستندات و مثال‌ها

---

## [۱.۰.۰] - ۱۴۰۵-۰۸-۱۵

### اضافه شده 🎉

**نسخه اولیه:**
- Authentication (username/password یا cookies)
- Retail shops و warehouses APIs
- Products API (search, details, pricing)
- Customer management (CRUD, addresses, search)
- Invoice management (create, register, cancel)
- Sales order management
- Stock و pricing queries
- Cashier session management
- Automatic retry logic
- Comprehensive logging
- Bilingual documentation (Farsi + English)

---

## English Version

All notable changes to this project are documented in this file.

### Format

This project follows [Semantic Versioning](https://semver.org/).

**Versions**: MAJOR.MINOR.PATCH
- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

---

## [1.2.0] - 2026-12-11

### Added 🎉

- **Voucher/Discount API**
  - `get_vouchers()` - retrieve voucher list
  - `apply_voucher()` - apply voucher to invoice
  - `create_voucher()` - create new voucher

- **Error Handling Improvements**
  - `RahkaranNetworkError` for network errors
  - `RahkaranTimeoutError` for timeout errors
  - Better error messages with more details

- **Documentation**
  - Example `04_error_handling.py`
  - Example `05_sales_order.py`
  - CONTRIBUTING.md guide

### Changed ✨

- Improved retry logic performance with exponential backoff
- Added comprehensive logging
- Better SSL/TLS handling for on-premise deployments
- Improved type hints across all methods

### Breaking Changes ⚠️

- `RahkaranError` is now base class for all exceptions
- `base_url` variable automatically removes trailing slash

### Fixed 🐛

- Fixed reconnection issue on timeout
- Fixed decoding of empty responses
- Fixed cookie management in long sessions

### Removed 📦

- Dropped Python 3.7 support (Python 3.8+ required)
- Removed `auth_compat.py`, using native methods

---

## [1.1.0] - 2026-10-20

### Added 🎉

- **Pydantic Models**
  - `Customer` - Customer model
  - `Product` - Product model
  - `Invoice` - Invoice model
  - `SalesOrder` - Sales order model

- **Constants and Enums**
  - `RetailSalesOrderStatus` - Order statuses
  - `RetailSalesOrderBillIssueTime` - Bill issue times
  - `DateFormat` - Date formats

- **New Methods**
  - `ensure_customer()` - Create or retrieve customer
  - `get_products()` - Advanced product retrieval
  - `build_sales_order_document()` - Build order document

### Changed ✨

- Improved code organization and modularity
- Added complete type hints
- Improved documentation and examples

---

## [1.0.0] - 2026-08-15

### Added 🎉

**Initial Release:**
- Authentication (username/password or cookies)
- Retail shops and warehouses APIs
- Products API (search, details, pricing)
- Customer management (CRUD, addresses, search)
- Invoice management (create, register, cancel)
- Sales order management
- Stock and pricing queries
- Cashier session management
- Automatic retry logic
- Comprehensive logging
- Bilingual documentation (Farsi + English)

---

## نحوه شرکت | How to Contribute

برای اضافه کردن item جدید به CHANGELOG:

1. یک بخش جدید در بالای فایل ایجاد کنید
2. شماره نسخه جدید را بنویسید (با تاریخ)
3. تغییرات را به دسته‌بندی‌های زیر تقسیم کنید:
   - `### اضافه شده 🎉` / `### Added 🎉`
   - `### بهبود ✨` / `### Changed ✨`
   - `### تغییرات نقطه‌گیری ⚠️` / `### Breaking Changes ⚠️`
   - `### رفع شده 🐛` / `### Fixed 🐛`
   - `### حذف شده 📦` / `### Removed 📦`

---

**نسخه فعلی | Current Version**: 1.2.0  
**آخرین بروزرسانی | Last Updated**: 1405-10-15 (2026-12-11)
