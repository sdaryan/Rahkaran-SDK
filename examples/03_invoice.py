"""
مثال ۳: ثبت صورتحساب فروش
Example 3: Sales Invoice Registration
"""

from rahkaran_sdk import RahkaranClient
from datetime import datetime

def main():
    client = RahkaranClient(
        base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
        username="your_username",
        password="your_password"
    )
    
    # ۱. دریافت اطلاعات پایه
    print("🔍 دریافت اطلاعات پایه...")
    
    # فروشگاه‌ها
    shops = client.get_retail_shops()
    store_id = 9  # انبار پیش‌فرض
    
    # محصولات
    products = client.get_all_products(store_id=store_id)
    print(f"✓ تعداد محصولات: {len(products)}")
    
    # سیاست‌های تسویه
    policies = client.get_settlement_policies()
    settlement_id = policies['result'][0]['id']  # نقد
    
    # ۲. ایجاد یا یافتن مشتری
    print("\n👤 ایجاد مشتری...")
    customer_id = client.ensure_customer(
        national_id="9876543210",
        first_name="محمد",
        last_name="احمدی",
        mobile="09130000000",
        city="تهران"
    )
    print(f"✓ مشتری: {customer_id}")
    
    # ۳. آماده‌سازی آیتم‌های فاکتور
    print("\n📋 آماده‌سازی آیتم‌ها...")
    items = []
    
    for i, product in enumerate(products[:3]):
        item = {
            "productId": product['id'],
            "quantity": i + 1,
            "unitId": product['units'][0]['id'],
            "fee": 100000 * (i + 1),
        }
        items.append(item)
        print(f"  - {product['name']}: {item['quantity']} عدد @ {item['fee']} تومان")
    
    # ۴. ثبت فاکتور
    print("\n📄 ثبت فاکتور...")
    result = client.create_sales_invoice(
        customer_id=customer_id,
        store_id=store_id,
        settlement_policy_id=settlement_id,
        items=items,
        date=datetime.now().strftime("dddd, DD MMMM YYYY")
    )
    
    if result.get('success'):
        invoice_id = result['result']
        print(f"✓ فاکتور ثبت شد")
        print(f"  شناسه: {invoice_id}")
        
        # ۵. دریافت فاکتور
        print("\n📥 دریافت فاکتور...")
        invoice = client.get_invoice(invoice_id)
        print(f"  مشتری: {invoice['result']['customerId']}")
        print(f"  مجموع: {invoice['result']['price']} تومان")
    else:
        print(f"✗ خطا: {result.get('error')}")

if __name__ == "__main__":
    main()
