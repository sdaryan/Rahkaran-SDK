"""
مثال ۱: شروع سریع
Example 1: Quick Start
"""

from rahkaran_sdk import RahkaranClient

def main():
    # تنظیم کلاینت
    client = RahkaranClient(
        base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
        username="your_username",
        password="your_password"
    )
    
    # ۱. دریافت فروشگاه‌های خرده‌فروشی
    print("📦 دریافت فروشگاه‌ها...")
    shops = client.get_retail_shops()
    for shop in shops.get('result', []):
        print(f"  - {shop['name']} (ID: {shop['id']})")
    
    # ۲. دریافت تمام محصولات
    print("\n📊 دریافت محصولات...")
    store_id = 9
    products = client.get_all_products(store_id=store_id)
    print(f"  تعداد محصولات: {len(products)}")
    for product in products[:5]:
        print(f"  - {product['name']} (کد: {product['code']})")
    
    # ۳. دریافت موجودی
    print("\n📈 بررسی موجودی...")
    if products:
        product_id = products[0]['id']
        remaining = client.get_remaining(store_id=store_id, product_id=product_id)
        print(f"  موجودی: {remaining['result']['remaining']} عدد")
    
    # ۴. دریافت قیمت
    print("\n💰 دریافت قیمت‌ها...")
    if products:
        product = products[0]
        retail_shop_id = shops['result'][0]['id']
        unit_id = product['units'][0]['id']
        
        price = client.get_price(
            retail_shop_id=retail_shop_id,
            product_id=product['id'],
            unit_id=unit_id
        )
        print(f"  قیمت: {price['result']['price']} تومان")

if __name__ == "__main__":
    main()
