"""
مثال ۵: سفارش فروش
Example 5: Sales Order
"""

from rahkaran_sdk import RahkaranClient, RetailSalesOrderBillIssueTime
from datetime import datetime

def main():
    client = RahkaranClient(
        base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
        username="your_username",
        password="your_password"
    )
    
    # ۱. دریافت اطلاعات پایه
    print("🔍 دریافت اطلاعات...")
    
    shops = client.get_retail_shops()
    shop_id = 6
    
    products = client.get_all_products(store_id=9)
    
    # ۲. ایجاد مشتری
    print("\n👤 ایجاد مشتری...")
    customer_id = client.ensure_customer(
        national_id="1111111111",
        first_name="رضا",
        last_name="رضایی",
        mobile="09140000000"
    )
    print(f"✓ مشتری: {customer_id}")
    
    # ۳. آماده‌سازی آیتم‌ها
    print("\n📋 آماده‌سازی آیتم‌ها...")
    items = []
    total_price = 0
    
    for product in products[:2]:
        quantity = 2
        fee = 150000
        price = quantity * fee
        
        item = {
            "productId": product['id'],
            "unitId": product['units'][0]['id'],
            "quantity": quantity,
            "storeId": 9,
            "fee": fee,
        }
        items.append(item)
        total_price += price
        print(f"  - {product['name']}: {quantity} عدد @ {fee} تومان")
    
    # ۴. ساخت document سفارش
    print("\n📄 ساخت document سفارش...")
    document = RahkaranClient.build_sales_order_document(
        customer_id=customer_id,
        settlement_policy_id=8,  # نقد
        store_id=shop_id,
        document_pattern_id=1,
        items=items,
        price=total_price,
        date=datetime.now().strftime("dddd, DD MMMM YYYY"),
        description="سفارش آزمایشی",
        bill_issue_time=RetailSalesOrderBillIssueTime.AFTER_DELIVERY
    )
    
    # ۵. محاسبه سیاست‌ها
    print("\n🧮 محاسبه سیاست‌ها...")
    policy_response = client.calculate_sales_order_policies(document)
    
    if policy_response:
        print("✓ سیاست‌ها محاسبه شدند")
        # استفاده از response محاسبه شده‌شده
        order_payload = policy_response
    else:
        # اگر محاسبه سیاست خالی بود، document اصلی را استفاده کن
        order_payload = document
    
    # ۶. ثبت سفارش
    print("\n✅ ثبت سفارش...")
    result = client.register_sales_order(order_payload)
    
    if result.get('success'):
        print(f"✓ سفارش ثبت شد")
        print(f"  شناسه: {result.get('result')}")
    else:
        print(f"✗ خطا: {result.get('error')}")

if __name__ == "__main__":
    main()
