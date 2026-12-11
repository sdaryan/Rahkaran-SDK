"""
کلاینت اصلی SDK راهکاران
Main Rahkaran SDK Client
"""

import json
import requests
import logging
import time
from datetime import datetime
from typing import Optional, Dict, List, Any, Union, Iterator

from .urls import URLs
from .exceptions import (
    RahkaranError,
    RahkaranAuthError,
    RahkaranServerError,
    RahkaranClientError,
    RahkaranNetworkError,
    RahkaranTimeoutError,
)
from .constants import RetailSalesOrderBillIssueTime, RetailSalesOrderStatus, DateFormat

# تلاش برای import کتابخانه احراز هویت
try:
    from rahkaran_auth import RahkaranAuth
except ImportError:
    RahkaranAuth = None

logger = logging.getLogger(__name__)


class RahkaranClient:
    """
    کلاینت پیشرفته برای تعامل با API های ERP راهکاران
    Advanced client for interacting with Rahkaran ERP APIs.
    
    Features:
    - 🔐 Authentication with username/password or cookies
    - 📦 Full Retail (ESales) API support
    - 📊 Logistics & Voucher APIs
    - ⚡ Automatic retry logic and error handling
    - 📝 Comprehensive logging
    - 🔄 Session management
    
    Example:
        >>> client = RahkaranClient(
        ...     "https://example.rahkaran.ir/sgXg/xXXXXXXXX",
        ...     username="user",
        ...     password="pass"
        ... )
        >>> shops = client.get_retail_shops()
        >>> products = client.get_all_products(store_id=9)
    """
    
    # Rahkaran expects dates in this format
    RAHKARAN_DATE_FORMAT = DateFormat.RAHKARAN

    def __init__(
        self,
        base_url: str,
        username: Optional[str] = None,
        password: Optional[str] = None,
        cookies: Optional[Dict] = None,
        verify_ssl: bool = True,
        timeout: int = 30,
        max_retries: int = 3,
        retry_backoff: float = 1.0,
    ):
        """
        شروع کلاینت
        Initialize the Rahkaran client.

        Args:
            base_url: آدرس پایه (مثال: https://example.rahkaran.ir/sgXg/xXXXXXXXX)
                     Base URL (e.g., https://example.rahkaran.ir/sgXg/xXXXXXXXX)
            username: نام کاربری برای احراز هویت | Username for authentication
            password: رمز عبور | Password
            cookies: کوکی‌های از قبل احراز شده | Pre-authenticated cookies
            verify_ssl: تایید گواهی SSL (برخی نسخه‌های محلی از گواهی خودامضا استفاده می‌کنند)
                       Verify SSL certificates (some on-premise use self-signed)
            timeout: timeout برای درخواست‌ها (ثانیه) | Request timeout in seconds
            max_retries: حداکثر تلاش‌های مجدد | Maximum retry attempts
            retry_backoff: ضریب تاخیر بین تلاش‌ها | Backoff factor between retries
        """
        if max_retries < 1 or timeout <= 0 or retry_backoff < 0:
            raise ValueError('Require max_retries >= 1, timeout > 0 and retry_backoff >= 0')
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.retry_backoff = retry_backoff

        self.session = requests.Session()
        self._setup_headers()

        if not verify_ssl:
            self.session.verify = False

        if cookies:
            self.session.cookies.update(cookies)
        elif username and password:
            self._authenticate(username, password)
        else:
            logger.warning(
                "Client initialized without credentials or cookies. "
                "Some operations may fail."
            )

    def __enter__(self):
        return self

    def close(self):
        self.session.close()

    def __exit__(self, exc_type, exc, tb):
        self.close()

    def _setup_headers(self) -> None:
        """تنظیم headers درخواست‌ها"""
        self.session.headers.update({
            "Content-Type": "application/json",
            "User-Agent": "RahkaranSDK/1.1.0rc1 (Python)",
            "Accept": "application/json",
        })

    def _authenticate(self, username: str, password: str) -> None:
        """
        احراز هویت با نام کاربری و رمز عبور
        Authenticate using username and password.
        """
        if not RahkaranAuth:
            raise ImportError(
                "rahkaran-auth library not found. "
                "Install it with: pip install git+https://github.com/mmdmirh/Rahkaran_login_webservice.git"
            )

        try:
            logger.info(f"Authenticating user: {username}")
            auth = RahkaranAuth()
            result = auth.login(self.base_url, username, password)

            if result.get("success"):
                cookies = result.get("cookies", {})
                self.session.cookies.update(cookies)
                logger.info("✓ Authentication successful")
            else:
                error_msg = result.get("error", "Unknown login error")
                raise RahkaranAuthError(f"Authentication failed: {error_msg}")

        except RahkaranAuthError:
            raise
        except Exception as e:
            raise RahkaranAuthError(f"Authentication process failed: {str(e)}")

    def _request(
        self,
        method: str,
        endpoint: str,
        time_out: Optional[int] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """
        درخواست داخلی با مدیریت خطا و retry logic
        Internal request handler with error mapping and retry logic.
        """
        url = URLs.build_url(self.base_url, endpoint)
        time_out = time_out or self.timeout

        attempts = self.max_retries if method.upper() == 'GET' else 1
        kwargs.setdefault('allow_redirects', False)
        for attempt in range(attempts):
            try:
                response = self.session.request(
                    method,
                    url,
                    timeout=time_out,
                    **kwargs,
                )

                return self._handle_response(response)

            except requests.Timeout:
                raise RahkaranTimeoutError(
                    f"Request timed out after {time_out} seconds"
                )
            except requests.ConnectionError as e:
                if attempt < attempts - 1:
                    wait_time = self.retry_backoff * 2 ** attempt
                    logger.warning(
                        f"Connection error, retrying in {wait_time}s... "
                        f"(attempt {attempt + 1}/{self.max_retries})"
                    )
                    time.sleep(wait_time)
                else:
                    raise RahkaranNetworkError(f"Network error: {str(e)}")
            except requests.RequestException as e:
                raise RahkaranNetworkError(f"Request failed: {str(e)}")

    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """
        مدیریت پاسخ و بررسی خطاها
        Handle response and check for errors.
        """
        # مدیریت خطاهای HTTP
        if 300 <= response.status_code < 400:
            raise RahkaranClientError(f'Unexpected redirect ({response.status_code}); check base_url')
        if response.status_code == 401 or response.status_code == 403:
            raise RahkaranAuthError(
                f"Unauthorized ({response.status_code}): {response.text[:200]}"
            )
        elif response.status_code >= 500:
            raise RahkaranServerError(
                f"Server Error ({response.status_code}): {response.text[:200]}"
            )
        elif response.status_code >= 400:
            raise RahkaranClientError(
                f"Client Error ({response.status_code}): {response.text[:200]}"
            )

        # پردازش پاسخ
        if not response.content:
            return {}

        try:
            # حذف BOM اگر وجود داشت
            text = response.text
            if text.startswith("\ufeff"):
                return json.loads(text[1:])

            return response.json()
        except ValueError:
            logger.warning('Expected JSON but received non-JSON content')
            return {"raw_text": response.text}

    # ==================== Retail / ESales APIs ====================

    def get_retail_shops(self, with_stores: bool = True) -> Dict[str, Any]:
        """
        دریافت لیست فروشگاه‌های خرده‌فروشی
        Fetch list of retail shops.
        
        Returns:
            {'result': [{'id': 6, 'name': 'فروشگاه اصلی', ...}, ...]}
        """
        return self._request('GET', URLs.GET_RETAIL_SHOPS, params={'withStores': str(with_stores).lower()})

    def get_warehouses(self) -> List[Dict[str, Any]]:
        """
        دریافت لیست انبارها
        Fetch list of warehouses.
        
        Returns:
            لیست انبارها | List of warehouses
        """
        return [dict(store, shop_id=shop.get('id'), shop_name=shop.get('name'))
                for shop in self.get_retail_shops()['result']
                for store in (shop.get('stores') or [])]

    def get_products(
        self,
        store_id: int,
        skip: int = 0,
        take: int = 50,
    ) -> Dict[str, Any]:
        """
        دریافت محصولات (با صفحه‌بندی)
        Fetch products with pagination.
        
        Args:
            store_id: شناسه فروشگاه | Store ID
            skip: تعداد رکوردهای برای رد کردن | Number of records to skip
            take: تعداد رکوردهای برای واکشی | Number of records to fetch
        
        Returns:
            {'result': [...], 'rowCount': int}
        """
        if skip < 0 or take < 1:
            raise ValueError('Require skip >= 0 and take >= 1')
        params = {'storeId': store_id, 'from': skip, 'numberOfRecords': take}
        return self._request("GET", URLs.GET_PRODUCTS, params=params)

    def iter_products(self, store_id: int, page_size: int = 100, *, offset: int = 0,
                      limit: Optional[int] = None) -> Iterator[Dict[str, Any]]:
        """Read lazily; advance by the number returned, even on capped servers."""
        if page_size < 1 or offset < 0 or (limit is not None and limit < 0):
            raise ValueError('Invalid pagination bounds')
        previous = None
        while limit is None or limit > 0:
            size = page_size if limit is None else min(page_size, limit)
            data = self.get_products(store_id, offset, size)
            rows = data.get('result') if isinstance(data, dict) else None
            if not isinstance(rows, list) or len(rows) > size:
                raise RahkaranClientError('Unexpected product page')
            if not rows:
                return
            if rows == previous:
                raise RahkaranClientError('Server repeated the previous product page')
            previous = rows
            yield from rows
            offset += len(rows)
            if limit is not None:
                limit -= len(rows)

    def get_all_products(self, store_id: int) -> List[Dict[str, Any]]:
        """
        دریافت تمام محصولات (بدون صفحه‌بندی)
        Fetch all products (handles pagination automatically).
        
        Args:
            store_id: شناسه فروشگاه | Store ID
        
        Returns:
            لیست تمام محصولات | List of all products
        """
        return list(self.iter_products(store_id))

    def get_product(self, product_id: int) -> Dict[str, Any]:
        """
        دریافت محصول واحد
        Fetch a single product by ID.
        """
        return self._request("GET", URLs.GET_PRODUCT, params={"Id": product_id})

    def get_remaining(self, store_id: int, product_id: int, tracking_factor_id: Optional[int] = None) -> Dict[str, Any]:
        """
        دریافت موجودی محصول
        Get remaining stock for a product in a store.
        
        Args:
            store_id: شناسه انبار | Store ID
            product_id: شناسه محصول | Product ID
        
        Returns:
            {'result': {'remaining': 10, ...}}
        """
        params = {
            "storeId": store_id,
            "productId": product_id,
        }
        if tracking_factor_id is not None:
            params['trackingFactorId'] = tracking_factor_id
        return self._request('POST', URLs.GET_REMAINING, json=params)

    def get_price(
        self,
        retail_shop_id: int,
        product_id: int,
        unit_id: int,
        customer_id: Optional[int] = None,
        quantity: float = 1,
    ) -> Dict[str, Any]:
        """
        دریافت قیمت محصول
        Get price for a product.
        
        Args:
            retail_shop_id: شناسه فروشگاه خرده‌فروشی | Retail shop ID
            product_id: شناسه محصول | Product ID
            unit_id: شناسه واحد | Unit ID
        
        Returns:
            {'result': {'price': 100000, 'currency': 'IRR'}}
        """
        item = dict(itemId=product_id, productId=product_id, unitId=unit_id, quantity=quantity)
        return self.get_batch_prices(retail_shop_id, [item], customer_id)

    def get_batch_prices(
        self,
        retail_shop_id: int,
        items: List[Dict[str, Any]],
        customer_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        دریافت قیمت‌های متعدد محصولات
        Get prices for multiple products in batch.
        
        Args:
            retail_shop_id: شناسه فروشگاه | Retail shop ID
            items: لیست از {'productId': int, 'unitId': int}
        """
        payload = {
            "retailShopId": retail_shop_id,
            "customerId": customer_id or 0,
            "items": [dict({'itemId': row['productId'], 'quantity': 1}, **row) for row in items],
        }
        return self._request("POST", URLs.GET_PRICE, json=payload)

    # ==================== Customer APIs ====================

    def get_customers(
        self,
        from_: int = 0,
        count: int = 100,
        name: Optional[str] = None,
        national_id: Optional[str] = None,
        mobile: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        دریافت لیست مشتریان
        Retrieve customers with optional filters.
        
        Args:
            from_: شروع صفحه‌بندی | Pagination start
            count: تعداد رکوردها | Record count
            name: فیلتر نام | Name filter
            national_id: فیلتر کد ملی | National ID filter
            mobile: فیلتر موبایل | Mobile filter
        
        Returns:
            {'result': [...], 'rowCount': int}
        """
        params = {
            "from": from_,
            "numberOfRecords": count,
        }
        if name:
            params["name"] = name
        if national_id:
            params["nationalId"] = national_id
        if mobile:
            params["mobile"] = mobile

        return self._request("GET", URLs.GET_CUSTOMERS, params=params)

    def create_customer(self, customer_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        ثبت مشتری جدید
        Register a new customer.
        
        Args:
            customer_data: {'FirstName': str, 'Lastname': str, 'Nationalcode': str, ...}
        
        Returns:
            {'result': customer_id}
        """
        return self._request("POST", URLs.CUSTOMER, json=customer_data)

    def ensure_customer(
        self,
        national_id: str,
        first_name: str,
        last_name: str,
        mobile: str,
        city: str = "تهران",
        address: str = "",
    ) -> int:
        """
        بررسی و ایجاد مشتری اگر وجود نداشت
        Check if customer exists, create if not.
        
        Returns:
            شناسه مشتری | Customer ID
        """
        # جستجو برای مشتری موجود
        result = self.get_customers(national_id=national_id)
        customers = result.get("result", [])

        if customers:
            return customers[0].get("id")

        # ایجاد مشتری جدید
        logger.info(f"Creating new customer: {first_name} {last_name}")
        customer_data = {
            "FirstName": first_name,
            "Lastname": last_name,
            "Nationalcode": national_id,
            "mobile": mobile,
        }
        response = self.create_customer(customer_data)
        customer_id = response.get("result")

        # اضافه کردن آدرس
        if customer_id:
            self.add_customer_address(customer_id, city, address)

        return customer_id

    def add_customer_address(
        self,
        customer_id: int,
        city: str,
        address_detail: str,
        address_name: str = "آدرس پیش‌فرض",
    ) -> Dict[str, Any]:
        """
        اضافه کردن آدرس برای مشتری
        Add address to customer.
        """
        # دریافت شناسه شهر
        places = self.get_places()
        city_id = None

        for place in places.get("result", []):
            if place.get("type") == "City" and place.get("name") == city:
                city_id = place.get("id")
                break

        if not city_id:
            logger.warning(f"City '{city}' not found")
            city_id = 1  # پیش‌فرض

        payload = {
            "Customer": customer_id,
            "AddressData": {
                "CityId": city_id,
                "Detail": address_detail,
                "Name": address_name,
                "Isdefault": True,
            },
        }
        return self._request("POST", URLs.ADDRESS, json=payload)

    def get_places(self) -> Dict[str, Any]:
        """
        دریافت لیست شهرها و کشورها
        Fetch list of countries and cities.
        """
        return self._request("GET", URLs.GET_PLACES)

    # ==================== Invoice APIs ====================

    def get_settlement_policies(
        self,
        settlement_id: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        دریافت سیاست‌های تسویه
        Fetch settlement policies.
        
        Returns:
            {'result': [{'id': 8, 'name': 'نقد', ...}, ...]}
        """
        params = {}
        if settlement_id is not None:
            params["settlementPolicyId"] = settlement_id
        return self._request("GET", URLs.GET_SETTLEMENT_POLICIES, params=params)

    def create_sales_invoice(
        self,
        customer_id: int,
        store_id: int,
        settlement_policy_id: int,
        items: List[Dict[str, Any]],
        document_pattern_id: int = 1,
        date: Optional[str] = None,
        currency_id: int = 1,
        invoice_id: int = 0,
    ) -> Dict[str, Any]:
        """
        ثبت فاکتور فروش
        Register a sales invoice.
        
        Args:
            customer_id: شناسه مشتری
            store_id: شناسه انبار
            settlement_policy_id: شناسه سیاست تسویه
            items: لیست آیتم‌ها
            
        Example:
            >>> result = client.create_sales_invoice(
            ...     customer_id=1,
            ...     store_id=9,
            ...     settlement_policy_id=8,
            ...     items=[
            ...         {
            ...             'productId': 44,
            ...             'quantity': 2,
            ...             'unitId': 279,
            ...             'fee': 100000,
            ...         }
            ...     ]
            ... )
        """
        invoice_items = []
        total_price = 0
        total_net_price = 0

        for item in items:
            quantity = item.get("quantity", 0)
            fee = item.get("fee", 0)
            price = item.get("price", fee * quantity)
            net_price = item.get("netPrice", price)

            total_price += price
            total_net_price += net_price

            invoice_items.append({
                "productId": item.get("productId") or item.get("id"),
                "unitId": item.get("unitId", 1),
                "quantity": quantity,
                "storeId": item.get("storeId", store_id),
                "fee": fee,
                "price": price,
                "netPrice": net_price,
                "policies": item.get("policies", []),
            })

        payload = {
            "Id": invoice_id,
            "date": date or datetime.now().strftime(self.RAHKARAN_DATE_FORMAT),
            "customerId": customer_id,
            "storeId": store_id,
            "settlementPolicyId": settlement_policy_id,
            "documentPatternId": document_pattern_id,
            "currencyId": currency_id,
            "price": total_price,
            "netPrice": total_net_price,
            "items": invoice_items,
            "policies": [],
        }

        logger.info(f"Creating invoice for customer {customer_id}")
        return self.register_invoice(payload)

    def register_invoice(
        self,
        invoice_payload: Dict[str, Any],
        receipts: Optional[List[Dict]] = None,
        payments: Optional[List[Dict]] = None,
    ) -> Dict[str, Any]:
        """
        ثبت فاکتور
        Register invoice.
        """
        if "document" in invoice_payload:
            payload = invoice_payload
        else:
            payload = {
                "document": invoice_payload,
                "receipts": receipts or [],
                "payments": payments or [],
            }
        return self._request("POST", URLs.REGISTER_INVOICE, json=payload)

    def get_invoice(self, invoice_id: int) -> Dict[str, Any]:
        """
        دریافت فاکتور واحد
        Get single invoice by ID.
        """
        return self._request("GET", URLs.GET_INVOICE, params={"Id": invoice_id})

    def get_invoices(self, customer_id: int) -> Dict[str, Any]:
        """
        دریافت فاکتورهای مشتری
        Get invoices for a customer.
        """
        return self._request(
            "GET",
            URLs.GET_INVOICES,
            params={"Customer ID": customer_id},
        )

    # ==================== Sales Order APIs ====================

    @staticmethod
    def build_sales_order_document(
        customer_id: int,
        settlement_policy_id: int,
        store_id: int,
        document_pattern_id: int,
        items: List[Dict[str, Any]],
        price: Optional[float] = None,
        net_price: Optional[float] = None,
        currency_id: int = 1,
        document_id: int = 0,
        date: Optional[str] = None,
        description: Optional[str] = None,
        bill_issue_time: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        ساخت document سفارش فروش
        Build a sales order document.
        """
        total = price if price is not None else sum(
            (i.get("fee", 0) or 0) * (i.get("quantity", 0) or 0) for i in items
        )

        document = {
            "id": document_id,
            "date": date
            or datetime.now().strftime(DateFormat.RAHKARAN),
            "customerId": customer_id,
            "currencyId": currency_id,
            "settlementPolicyId": settlement_policy_id,
            "storeId": store_id,
            "documentPatternId": document_pattern_id,
            "price": total,
            "netPrice": net_price if net_price is not None else total,
            "items": items,
            "policies": [],
        }

        if description:
            document["description"] = description
        if bill_issue_time:
            document["BillIssueTime"] = bill_issue_time

        return document

    def register_sales_order(self, order_payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        ثبت سفارش فروش
        Register a sales order.
        """
        payload = (
            order_payload
            if "document" in order_payload
            else {"document": order_payload}
        )
        return self._request("POST", URLs.REGISTER_SALES_ORDER, json=payload)

    def calculate_sales_order_policies(
        self,
        document: Dict[str, Any],
    ) -> Dict[str, Any]:
        """
        محاسبه سیاست‌های سفارش
        Calculate sales order policies.
        """
        payload = (
            document
            if "document" in document
            else {"document": document}
        )
        return self._request("POST", URLs.CALCULATE_SALES_ORDER_POLICY, json=payload)

    @staticmethod
    def get_policy_effect(
        document_or_policies: Union[Dict, List],
        policy_id: int,
    ) -> Optional[Dict[str, Any]]:
        """
        دریافت اثر سیاست خاص
        Get a specific policy's effect by ID.
        """
        policies = document_or_policies
        if isinstance(document_or_policies, dict):
            policies = document_or_policies.get("policies", [])

        for p in policies or []:
            if p.get("policyId") == policy_id:
                return p
        return None

    # ==================== Cashier APIs ====================

    def cashier_login(self, machine_name: str) -> bool:
        """
        ورود صندوق
        Open cashier session.
        
        Required for sales operations on some Rahkaran instances.
        """
        url = f"{self.base_url}/Services/Retail/RetailAuthenticationService.svc/CashierLogin"
        try:
            response = self.session.post(
                url,
                json={"machineName": machine_name},
                timeout=self.timeout,
            )
            if response.status_code == 200:
                logger.info(f"✓ Cashier login successful for {machine_name}")
                return True
        except Exception as e:
            logger.warning(f"Cashier login failed: {e}")
        return False

    def cashier_tick(self) -> bool:
        """
        نگاه‌داشتن جلسه صندوق
        Keep cashier session alive.
        """
        url = f"{self.base_url}/Services/Retail/RetailAuthenticationService.svc/Tick"
        try:
            response = self.session.get(url, timeout=self.timeout)
            return response.status_code == 200 and "true" in response.text.lower()
        except Exception:
            return False

    # ==================== Voucher APIs ====================

    def get_voucher_specification(self, code: int) -> Dict[str, Any]:
        """
        دریافت مشخصات کوپن
        Get voucher specification by code.
        """
        return self._request(
            "GET",
            URLs.GET_VOUCHER_SPEC,
            params={"code": code},
        )

    def register_voucher(self, voucher_payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        ثبت کوپن
        Register a new voucher.
        """
        payload = (
            voucher_payload
            if "voucher" in voucher_payload
            else {"voucher": voucher_payload}
        )
        return self._request("POST", URLs.REGISTER_VOUCHER, json=payload)

    def get_tracking_factors(self):
        return self._request('GET', URLs.GET_TRACKING_FACTORS)

    def is_voucher_exists(self, voucher_id: int):
        return self._request('POST', URLs.IS_VOUCHER_EXISTS, json={'voucherID': voucher_id})

    def get_part_by_code(self, code: str) -> Dict[str, Any]:
        """
        دریافت محصول با کد
        Get product/part by code.
        """
        return self._request(
            "GET",
            URLs.GET_PART_BY_CODE,
            params={"code": code},
        )
