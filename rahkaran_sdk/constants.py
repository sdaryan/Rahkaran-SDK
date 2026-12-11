"""
ثابت‌های SDK راهکاران
Rahkaran SDK Constants
"""


class RetailSalesOrderBillIssueTime:
    """
    مقطع صدور صورتحساب - BillIssueTime on ESalesOrderDocument
    
    تعیین می‌کند چه زمانی صورتحساب صادر شود (قبل یا بعد از تحویل کالا)
    When the invoice is issued relative to delivery of the goods.
    """
    BEFORE_DELIVERY = "BeforeDelivery"  # قبل از تحویل
    AFTER_DELIVERY = "AfterDelivery"    # بعد از تحویل


class RetailSalesOrderStatus:
    """
    وضعیت سفارش فروش - Sales-order lifecycle state
    
    وضعیت‌های مختلفی که سفارش می‌تواند داشته باشد
    The sales-order lifecycle state Rahkaran reports back.
    """
    REGISTERED = "Registered"      # ثبت شده
    CONFIRMED = "Confirmed"        # تایید شده
    CLOSED = "Closed"              # بسته شده
    REJECTED = "Rejected"          # رد شده
    CONFIRMING = "Confirming"      # در حال تایید
    REJECTING = "Rejecting"        # در حال رد
    REGISTERING = "Registering"    # در حال ثبت


class InvoiceStatus:
    """وضعیت فاکتور"""
    DRAFT = "Draft"                # پیش‌نویس
    REGISTERED = "Registered"      # ثبت شده
    CANCELLED = "Cancelled"        # لغو شده
    FINALIZED = "Finalized"        # نهایی شده


class Gender:
    """جنسیت"""
    UNSPECIFIED = 0
    MALE = 1
    FEMALE = 2


class DateFormat:
    """فرمت‌های تاریخ"""
    RAHKARAN = "%A, %d %B %Y"      # مثال: Thursday, 09 July 2020
    ISO = "%Y-%m-%d"               # مثال: 2020-07-09
    JALALI = "%Y/%m/%d"            # مثال: 1399/04/19
