"""
تست‌های SDK
SDK Tests
"""

import unittest
from unittest.mock import Mock, patch, MagicMock
import requests

from rahkaran_sdk import (
    RahkaranClient,
    RahkaranAuthError,
    RahkaranServerError,
    RahkaranClientError,
    RahkaranTimeoutError,
    RahkaranNetworkError,
)
from rahkaran_sdk.constants import (
    RetailSalesOrderStatus,
    RetailSalesOrderBillIssueTime,
)
from rahkaran_sdk.models import Customer, Product, SalesInvoice


class TestRahkaranClientInit(unittest.TestCase):
    """تست‌های مقدار‌دهی اولیه کلاینت"""
    
    def test_init_with_username_password(self):
        """تست ایجاد کلاینت با نام کاربری و رمز عبور"""
        with patch.object(RahkaranClient, '_authenticate'):
            client = RahkaranClient(
                base_url="https://example.com",
                username="user",
                password="pass"
            )
            self.assertEqual(client.base_url, "https://example.com")
            self.assertEqual(client.timeout, 30)
            self.assertEqual(client.max_retries, 3)
    
    def test_init_with_cookies(self):
        """تست ایجاد کلاینت با کوکی‌ها"""
        cookies = {"sessionId": "test123"}
        client = RahkaranClient(
            base_url="https://example.com",
            cookies=cookies
        )
        self.assertIn("sessionId", client.session.cookies)
    
    def test_init_custom_timeout(self):
        """تست تنظیم timeout دلخواه"""
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"},
            timeout=60
        )
        self.assertEqual(client.timeout, 60)
    
    def test_base_url_cleanup(self):
        """تست پاکیزه‌سازی URL"""
        client = RahkaranClient(
            base_url="https://example.com/",
            cookies={"test": "cookie"}
        )
        self.assertEqual(client.base_url, "https://example.com")


class TestRahkaranClientRequests(unittest.TestCase):
    """تست‌های درخواست‌ها"""
    
    @patch('requests.Session.request')
    def test_request_success(self, mock_request):
        """تست درخواست موفق"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.content = b'{"result": [{"id": 1, "name": "Test"}]}'
        mock_response.json.return_value = {"result": [{"id": 1, "name": "Test"}]}
        mock_request.return_value = mock_response
        
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
        
        result = client._request("GET", "/test")
        self.assertEqual(result["result"][0]["id"], 1)
    
    @patch('requests.Session.request')
    def test_request_timeout(self, mock_request):
        """تست timeout درخواست"""
        mock_request.side_effect = requests.Timeout("Connection timed out")
        
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
        
        with self.assertRaises(RahkaranTimeoutError):
            client._request("GET", "/test", time_out=5)
    
    @patch('requests.Session.request')
    def test_request_connection_error(self, mock_request):
        """تست خطای اتصال"""
        mock_request.side_effect = requests.ConnectionError("Connection failed")
        
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"},
            max_retries=1
        )
        
        with self.assertRaises(RahkaranNetworkError):
            client._request("GET", "/test")
    
    @patch('requests.Session.request')
    def test_request_401_unauthorized(self, mock_request):
        """تست خطای 401 (Unauthorized)"""
        mock_response = Mock()
        mock_response.status_code = 401
        mock_response.text = "Unauthorized"
        mock_request.return_value = mock_response
        
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
        
        with self.assertRaises(RahkaranAuthError):
            client._request("GET", "/test")
    
    @patch('requests.Session.request')
    def test_request_500_server_error(self, mock_request):
        """تست خطای 500 (Server Error)"""
        mock_response = Mock()
        mock_response.status_code = 500
        mock_response.text = "Internal Server Error"
        mock_request.return_value = mock_response
        
        client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
        
        with self.assertRaises(RahkaranServerError):
            client._request("GET", "/test")


class TestRahkaranClientMethods(unittest.TestCase):
    """تست‌های متدهای کلاینت"""
    
    def setUp(self):
        """آماده‌سازی برای هر تست"""
        self.client = RahkaranClient(
            base_url="https://example.com",
            cookies={"test": "cookie"}
        )
    
    @patch.object(RahkaranClient, '_request')
    def test_get_retail_shops(self, mock_request):
        """تست دریافت فروشگاه‌ها"""
        mock_request.return_value = {
            "result": [
                {"id": 1, "name": "فروشگاه ۱"},
                {"id": 2, "name": "فروشگاه ۲"}
            ]
        }
        
        result = self.client.get_retail_shops()
        self.assertEqual(len(result["result"]), 2)
        self.assertEqual(result["result"][0]["name"], "فروشگاه ۱")
    
    @patch.object(RahkaranClient, '_request')
    def test_get_warehouses(self, mock_request):
        """تست دریافت انبارها"""
        mock_request.return_value = {
            "result": [{"id": 2, "name": "فروشگاه", "stores": [{"id": 9, "name": "انبار اصلی"}]}]
        }
        
        result = self.client.get_warehouses()
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "انبار اصلی")
    
    @patch.object(RahkaranClient, '_request')
    def test_get_products(self, mock_request):
        """تست دریافت محصولات"""
        mock_request.return_value = {
            "result": [
                {"id": 44, "name": "محصول ۱", "code": "P001"},
                {"id": 45, "name": "محصول ۲", "code": "P002"}
            ],
            "rowCount": 2
        }
        
        result = self.client.get_products(store_id=9, skip=0, take=50)
        self.assertEqual(result["rowCount"], 2)
        self.assertEqual(len(result["result"]), 2)
    
    @patch.object(RahkaranClient, '_request')
    def test_get_remaining(self, mock_request):
        """تست دریافت موجودی"""
        mock_request.return_value = {
            "result": {"remaining": 10}
        }
        
        result = self.client.get_remaining(store_id=9, product_id=44)
        self.assertEqual(result["result"]["remaining"], 10)
    
    @patch.object(RahkaranClient, '_request')
    def test_get_customers(self, mock_request):
        """تست دریافت مشتریان"""
        mock_request.return_value = {
            "result": [
                {"id": 1, "firstName": "علی", "lastName": "علوی"}
            ],
            "rowCount": 1
        }
        
        result = self.client.get_customers(name="علی")
        self.assertEqual(len(result["result"]), 1)
        self.assertEqual(result["result"][0]["firstName"], "علی")


class TestBuildSalesOrder(unittest.TestCase):
    """تست‌های ساخت سفارش فروش"""
    
    def test_build_sales_order_document(self):
        """تست ساخت document سفارش"""
        items = [
            {
                "productId": 44,
                "unitId": 279,
                "quantity": 2,
                "fee": 100000
            }
        ]
        
        doc = RahkaranClient.build_sales_order_document(
            customer_id=1,
            settlement_policy_id=8,
            store_id=6,
            document_pattern_id=1,
            items=items,
            price=200000
        )
        
        self.assertEqual(doc["customerId"], 1)
        self.assertEqual(doc["storeId"], 6)
        self.assertEqual(doc["price"], 200000)
        self.assertEqual(len(doc["items"]), 1)
    
    def test_build_sales_order_with_description(self):
        """تست ساخت سفارش با توصیف"""
        items = []
        
        doc = RahkaranClient.build_sales_order_document(
            customer_id=1,
            settlement_policy_id=8,
            store_id=6,
            document_pattern_id=1,
            items=items,
            description="توصیف سفارش"
        )
        
        self.assertEqual(doc["description"], "توصیف سفارش")


class TestDataModels(unittest.TestCase):
    """تست‌های مدل‌های داده"""
    
    def test_customer_model(self):
        """تست مدل Customer"""
        customer = Customer(
            id=1,
            firstName="علی",
            lastName="علوی",
            nationalCode="1234567890",
            mobile="09120000000"
        )
        
        self.assertEqual(customer.first_name, "علی")
        self.assertEqual(customer.id, 1)
    
    def test_product_model(self):
        """تست مدل Product"""
        product = Product(
            id=44,
            name="محصول تست",
            code="TEST001",
            unitId=279,
            category="فئوی"
        )
        
        self.assertEqual(product.name, "محصول تست")
        self.assertEqual(product.code, "TEST001")


class TestConstants(unittest.TestCase):
    """تست‌های ثابت‌ها"""
    
    def test_retail_sales_order_status(self):
        """تست ثابت‌های وضعیت سفارش"""
        self.assertIsNotNone(RetailSalesOrderStatus.REGISTERED)
        self.assertIsNotNone(RetailSalesOrderStatus.CONFIRMED)
    
    def test_bill_issue_time(self):
        """تست ثابت‌های زمان صدور صورتحساب"""
        self.assertIsNotNone(RetailSalesOrderBillIssueTime.BEFORE_DELIVERY)
        self.assertIsNotNone(RetailSalesOrderBillIssueTime.AFTER_DELIVERY)


if __name__ == "__main__":
    unittest.main()
