"""
مثال ۲: مدیریت مشتریان
Example 2: Customer Management
"""

from rahkaran_sdk import RahkaranClient

def main():
    client = RahkaranClient(
        base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
        username="your_username",
        password="your_password"
    )
    
    # ۱. جستجوی مشتریان
    print("👥 جستجوی مشتریان...")
    customers = client.get_customers(name="علی", count=10)
    print(f"تعداد نتایج: {customers.get('rowCount', 0)}")
    
    for customer in customers.get('result', [])[:5]:
        print(f"  - {customer['firstName']} {customer['lastName']}")
        print(f"    کد ملی: {customer.get('nationalCode', 'N/A')}")
        print(f"    شماره تماس: {customer.get('mobile', 'N/A')}")
    
    # ۲. ایجاد مشتری جدید
    print("\n➕ ایجاد مشتری جدید...")
    customer_id = client.ensure_customer(
        national_id="1234567890",
        first_name="علی",
        last_name="علوی",
        mobile="09120000000",
        city="تهران",
        address="خیابان انقلاب، پلاک 123"
    )
    print(f"✓ مشتری ثبت شد (ID: {customer_id})")
    
    # ۳. اضافه کردن آدرس‌های اضافی
    print("\n📍 اضافه کردن آدرس‌های اضافی...")
    client.add_customer_address(
        customer_id=customer_id,
        city="تهران",
        address_detail="خیابان ولیعصر، پلاک 456",
        address_name="دفتر"
    )
    print("✓ آدرس اضافه شد")
    
    # ۴. دریافت شهرها
    print("\n🌍 دریافت شهرها...")
    places = client.get_places()
    cities = [p for p in places.get('result', []) if p.get('type') == 'City']
    for city in cities[:10]:
        print(f"  - {city['name']}")

if __name__ == "__main__":
    main()
