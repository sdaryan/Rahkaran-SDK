# Rahkaran-SDK

![نقشهٔ متحرک ارتباط کلاینت پایتون با سرویس‌های راهکاران](docs/media/rahkaran-sdk.gif)

[ویدیوی 4K](docs/media/rahkaran-sdk.mp4) · [کد تولید انیمیشن](tools/render_hero.py)

[English guide](README.en.md) | نسخهٔ پیشنهادی `1.1.0rc1` | [تغییرات](CHANGELOG.md)

این کتابخانه برای برنامه‌های پایتونی است که با دسترسی مجاز، از سرویس‌های فروش و لجستیک راهکاران استفاده می‌کنند؛ اتصال مستقیم به دیتابیس نیست. مبنا [پروژهٔ sdaryan](https://github.com/sdaryan/Rahkaran-SDK/tree/50ba5cd) است. قرارداد درخواست‌های کالا، انبار، موجودی و قیمت با [پیاده‌سازی مرجع mmdmirh](https://github.com/mmdmirh/rahkaran-sdk/tree/d903785) مقایسه شده است. این نسخه جایگزین کامل پکیج `rahkaran_client` یا SDK رسمی سازنده نیست.

## نصب و اتصال

ZIP را استخراج کنید. از پوشهٔ حاوی `setup.py`، با Python 3.11:

```sh
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install .
```

اگر Wheel را گرفته‌اید، به جای دستور آخر از `python -m pip install ./rahkaran_sdk-1.1.0rc1-py3-none-any.whl` استفاده کنید. نصب از PyPI فرض نشده است.

دو متغیر را در محیط اجرای برنامه تنظیم کنید: `RAHKARAN_URL` نشانی HTTPS محیط مجاز شما با مسیر استقرار و بدون `/Services` است؛ `RAHKARAN_COOKIES_JSON` یک شیء JSON از کوکی‌های نشست معتبر است (قالب: `{"cookie_name":"cookie_value"}`). کوکی را مانند رمز نگه دارید؛ آن را در کد، لاگ یا گیت ننویسید.

```python
import json, os
from rahkaran_sdk import RahkaranClient

with RahkaranClient(os.environ['RAHKARAN_URL'],
                    cookies=json.loads(os.environ['RAHKARAN_COOKIES_JSON'])) as api:
    stores = api.get_warehouses()
    if stores:
        for product in api.iter_products(stores[0]['id'], page_size=100, limit=10):
            print(product.get('code'))
```

این مثال چیزی ثبت نمی‌کند. اگر کاربر هیچ انبار قابل مشاهده‌ای نداشته باشد، خروجی خالی است. برای ورود با رمز به جای کوکی، پس از تأیید سازمان، وابستگی اختیاری را نصب کنید و `username=...` و `password=...` را از مخزن اسرار برنامه به سازنده بدهید:

```sh
python -m pip install git+https://github.com/mmdmirh/Rahkaran_login_webservice.git@8584f59c98a8dbadc7da739a966409a80a32e4ad
```

## انتخاب متد مناسب

- `get_retail_shops()` پاسخ خام فروشگاه‌ها را می‌دهد؛ `get_warehouses()` انبارهای تو‌در‌توی آن‌ها را به فهرستی با `shop_id` و `shop_name` تبدیل می‌کند. شناسهٔ فروشگاه و انبار را به جای هم ندهید.
- `get_products(store_id, skip=0, take=50)` یک صفحهٔ خام می‌دهد. `iter_products` ردیف‌ها را تدریجی تحویل می‌دهد؛ `offset` تعداد ردیف‌های اولیه برای عبور و `limit` حداکثر تعداد خروجی است. `get_all_products(store_id)` مانند نسخهٔ شخصی قبلی یک **لیست** در حافظه می‌سازد. صفحهٔ خالی پایان پیمایش است؛ خطای شبکه به معنی پایان داده نیست.
- `get_remaining(store_id, product_id, tracking_factor_id=None)` و `get_price(retail_shop_id, product_id, unit_id, customer_id=None, quantity=1)` درخواست‌های خواندنی با HTTP POST هستند. برای چند قیمت، `get_batch_prices(shop_id, items)` یک درخواست می‌فرستد؛ هر ردیف باید `productId` و `unitId` داشته باشد؛ پیش‌فرض `quantity` یک و `itemId` همان شناسهٔ محصول است. خروجی، پاسخ سرویس است؛ نه عدد قیمت یا موجودی.
- `get_tracking_factors()` و `is_voucher_exists(voucher_id)` برای استعلام‌اند. برای جست‌وجوی مشتری از `get_customers` استفاده کنید. `create_customer`، `register_invoice`، `register_sales_order` و `register_voucher` تغییر واقعی ایجاد می‌کنند. `build_sales_order_document` فقط دیکشنری محلی می‌سازد. [نمونه‌های قدیمی ثبت](examples/) را فقط پس از تطبیق شناسه‌ها و در محیط آزمایشی اجرا کنید.

## خطا، مهاجرت و آزمون

در `1.1.0rc1` نام پارامترهای پایتون `skip/take` حفظ شده، اما روی شبکه `from/numberOfRecords` ارسال می‌شوند. انبارها از `shops?withStores=true` می‌آیند؛ پاسخ قیمت و موجودی را مطابق سرویس سازمان تفسیر کنید. `max_retries` تعداد **کل تلاش‌ها** برای GET در خطای اتصال است (پیش‌فرض ۳)؛ timeout و POST در حلقهٔ SDK تکرار نمی‌شوند. اگر پاسخ ثبت نرسید، پیش از اقدام مجدد وضعیت سند را در سامانه بررسی کنید.

`RahkaranAuthError` برای 401/403: نشست و مجوز حساب را بررسی کنید. `RahkaranTimeoutError` و `RahkaranNetworkError`: نشانی، شبکه و زمان انتظار را کنترل کنید. `RahkaranServerError`: خطای سمت سرور. برای CA داخلی، مسیر فایل PEM مورد اعتماد را در `REQUESTS_CA_BUNDLE` قرار دهید؛ بررسی TLS را خاموش نکنید.

```sh
python -m unittest discover -s tests -v
```

در خطاهای HTTP، کد وضعیت گزارش می‌شود، نه بدنهٔ پاسخ ERP. نشانی استقرار نباید شامل نام کاربری، رمز، query یا fragment باشد. این محدودیت روی پارامترهای جست‌وجوی متدها اثری ندارد.

آزمون‌ها بدون اتصال به ERP هستند. پیش از بهره‌برداری، موجودی و قیمت یک کالای شناخته‌شده را در محیط آزمایشی با خود راهکاران مقایسه کنید. [کد کلاینت](rahkaran_sdk/client.py) · [مسیرها](rahkaran_sdk/urls.py) · [مجوز پروژه](LICENSE)
