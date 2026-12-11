"""
مثال ۴: مدیریت خطاها
Example 4: Error Handling
"""

from rahkaran_sdk import (
    RahkaranClient,
    RahkaranAuthError,
    RahkaranServerError,
    RahkaranClientError,
    RahkaranTimeoutError,
    RahkaranNetworkError,
    RahkaranError,
)
import logging

# تنظیم logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def handle_basic_errors():
    """نمونه‌ای از مدیریت خطاهای پایه"""
    print("=== مدیریت خطاهای پایه ===\n")
    
    try:
        client = RahkaranClient(
            base_url="https://wrong-url.example.com",
            username="user",
            password="pass"
        )
        shops = client.get_retail_shops()
        
    except RahkaranAuthError as e:
        print(f"❌ خطای احراز هویت: {e}")
        print("   اقدام: نام کاربری و رمز عبور را بررسی کنید")
        
    except RahkaranServerError as e:
        print(f"❌ خطای سرور: {e}")
        print("   اقدام: بعداً دوباره سعی کنید")
        
    except RahkaranClientError as e:
        print(f"❌ خطای درخواست: {e}")
        print("   اقدام: درخواست را بررسی کنید")
        
    except RahkaranTimeoutError as e:
        print(f"❌ خطای timeout: {e}")
        print("   اقدام: timeout را افزایش دهید")
        
    except RahkaranNetworkError as e:
        print(f"❌ خطای شبکه: {e}")
        print("   اقدام: اتصال اینترنت را بررسی کنید")
        
    except RahkaranError as e:
        print(f"❌ خطای راهکاران: {e}")
        
    except Exception as e:
        print(f"❌ خطای نامشخص: {e}")


def handle_specific_operations():
    """نمونه‌ای از مدیریت خطاها برای عملیات‌های خاص"""
    print("\n=== مدیریت خطاها برای عملیات‌های خاص ===\n")
    
    try:
        client = RahkaranClient(
            base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
            username="user",
            password="pass",
            timeout=10
        )
        
        # دریافت محصولات با مدیریت خطا
        try:
            products = client.get_all_products(store_id=999)
            print(f"✓ تعداد محصولات: {len(products)}")
        except RahkaranClientError as e:
            print(f"⚠️ خطا در دریافت محصولات: {e}")
            products = []
        
        # ایجاد مشتری با مدیریت خطا
        try:
            customer_id = client.ensure_customer(
                national_id="1234567890",
                first_name="تست",
                last_name="تست",
                mobile="09000000000"
            )
            print(f"✓ مشتری ایجاد شد: {customer_id}")
        except RahkaranServerError as e:
            print(f"⚠️ خطا در ایجاد مشتری: {e}")
            customer_id = None
        
        # ثبت فاکتور با مدیریت خطا
        if customer_id and products:
            try:
                items = [{
                    "productId": products[0]['id'],
                    "quantity": 1,
                    "unitId": products[0]['units'][0]['id'],
                    "fee": 100000
                }]
                
                result = client.create_sales_invoice(
                    customer_id=customer_id,
                    store_id=9,
                    settlement_policy_id=8,
                    items=items
                )
                
                if result.get('success'):
                    print(f"✓ فاکتور ثبت شد: {result['result']}")
                else:
                    print(f"⚠️ خطا در ثبت فاکتور: {result.get('error')}")
                    
            except RahkaranTimeoutError as e:
                print(f"⚠️ timeout در ثبت فاکتور: {e}")
            except RahkaranError as e:
                print(f"⚠️ خطا در ثبت فاکتور: {e}")
    
    except RahkaranAuthError as e:
        print(f"❌ ورود ناموفق: {e}")


def handle_with_retry():
    """نمونه‌ای از retry logic"""
    print("\n=== مدیریت خطاها با Retry ===\n")
    
    client = RahkaranClient(
        base_url="https://your-instance.rahkaran.ir/sgXg/xXXXXXXXX",
        username="user",
        password="pass",
        max_retries=3,
        retry_backoff=2.0
    )
    
    max_attempts = 3
    attempt = 0
    
    while attempt < max_attempts:
        try:
            attempt += 1
            print(f"تلاش {attempt}/{max_attempts}...")
            shops = client.get_retail_shops()
            print(f"✓ موفق: {len(shops['result'])} فروشگاه دریافت شد")
            break
            
        except RahkaranNetworkError as e:
            if attempt < max_attempts:
                print(f"⚠️ خطای شبکه: {e}")
                print(f"   دوباره سعی می‌کنم...")
            else:
                print(f"❌ ناموفق بعد از {max_attempts} تلاش")
                
        except RahkaranError as e:
            print(f"❌ خطا: {e}")
            break


if __name__ == "__main__":
    # اجرای مثال‌ها
    handle_basic_errors()
    handle_specific_operations()
    handle_with_retry()
