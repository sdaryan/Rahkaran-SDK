import unittest
from unittest.mock import Mock, call, patch
import requests
from rahkaran_sdk import RahkaranClient, RahkaranClientError, RahkaranNetworkError
from rahkaran_sdk.urls import URLs


class Contracts(unittest.TestCase):
    def setUp(self):
        self.api = RahkaranClient('https://erp.invalid', cookies={'sid': 'test'}, retry_backoff=0)
        self.addCleanup(self.api.close)

    def test_capped_pages_and_limit(self):
        self.api._request = Mock(side_effect=[{'result': [{'id': n}]} for n in range(3)])
        rows = self.api.iter_products(5, page_size=2, offset=10, limit=3)
        self.api._request.assert_not_called()
        self.assertEqual([r['id'] for r in rows], [0, 1, 2])
        self.assertEqual(self.api._request.call_args_list, [call('GET', URLs.GET_PRODUCTS, params={
            'storeId': 5, 'from': offset, 'numberOfRecords': size}) for offset, size in [(10, 2), (11, 2), (12, 1)]])

    def test_invalid_or_repeated_page(self):
        for responses in [[{}], [{'result':[1]}, {'result':[1]}]]:
            self.api._request = Mock(side_effect=responses)
            with self.assertRaises(RahkaranClientError):
                self.api.get_all_products(4)

    def test_empty_and_zero_limit(self):
        self.api._request = Mock(return_value={'result': []})
        self.assertEqual(list(self.api.iter_products(1, limit=0)), [])
        self.api._request.assert_not_called()
        self.assertEqual(self.api.get_all_products(1), [])

    def test_shops_and_stores(self):
        self.api._request = Mock(return_value={'result': [{'id': 2, 'name':'shop', 'stores':[{'id':3}]}]})
        self.assertEqual(self.api.get_warehouses(), [{'id':3, 'shop_id':2, 'shop_name':'shop'}])
        self.api._request.assert_called_once_with('GET', URLs.GET_RETAIL_SHOPS, params={'withStores':'true'})

    def test_price_and_stock(self):
        self.api._request = Mock()
        self.api.get_price(1, 2, 3, customer_id=4, quantity=5)
        self.api._request.assert_called_with('POST', URLs.GET_PRICE, json={'customerId':4, 'retailShopId':1,
            'items':[{'productId':2, 'itemId':2, 'unitId':3, 'quantity':5}]})
        self.api.get_remaining(1, 2, 3)
        self.api._request.assert_called_with('POST', URLs.GET_REMAINING, json={'storeId':1, 'productId':2, 'trackingFactorId':3})

    def test_logistics(self):
        self.api._request = Mock()
        self.api.get_tracking_factors()
        self.api._request.assert_called_with('GET', URLs.GET_TRACKING_FACTORS)
        self.api.is_voucher_exists(99)
        self.api._request.assert_called_with('POST', URLs.IS_VOUCHER_EXISTS, json={'voucherID':99})

    def test_post_never_retried(self):
        with patch.object(self.api.session, 'request', side_effect=requests.ConnectionError) as send:
            with self.assertRaises(RahkaranNetworkError):
                self.api.register_sales_order({})
            self.assertEqual(send.call_count, 1)
            self.assertFalse(send.call_args.kwargs['allow_redirects'])

    def test_get_recovers_and_context_closes(self):
        response = requests.Response()
        response.status_code = 200
        response._content = b'{}'
        with patch.object(self.api.session, 'close') as close, self.api as api:
            with patch.object(api.session, 'request', side_effect=[requests.ConnectionError, response]) as send:
                self.assertEqual(api.get_product(1), {})
                self.assertEqual(send.call_count, 2)
        close.assert_called_once()
