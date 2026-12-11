import unittest
from unittest.mock import patch

import requests

from rahkaran_sdk import RahkaranClient, RahkaranNetworkError, RahkaranServerError


class TransportContracts(unittest.TestCase):
    def setUp(self):
        self.client = RahkaranClient('https://erp.invalid/tenant', cookies={'sid': 'test'})
        self.addCleanup(self.client.close)

    def test_reject_ambiguous_or_credential_bearing_base(self):
        for url in ['relative/path', 'ftp://erp.invalid', 'https://u:p@erp.invalid',
                    'https://erp.invalid/?token=value', 'https://erp.invalid/#fragment']:
            with self.subTest(url=url), self.assertRaises(ValueError):
                RahkaranClient(url)

    def test_response_contracts(self):
        for content, expected in [(b'', {}), (b'\xef\xbb\xbf{"result": 2}', {'result': 2}),
                                  (b'[1,2]', [1, 2]), (b'plain', {'raw_text': 'plain'})]:
            with self.subTest(content=content):
                response = requests.Response()
                response.status_code = 200
                response.encoding = 'utf-8'
                response._content = content
                self.assertEqual(self.client._handle_response(response), expected)

    def test_server_error_does_not_echo_payload(self):
        response = requests.Response()
        response.status_code = 503
        response._content = b'confidential customer record'
        with self.assertRaises(RahkaranServerError) as raised:
            self.client._handle_response(response)
        self.assertIn('503', str(raised.exception))
        self.assertNotIn('confidential', str(raised.exception))

    def test_network_error_does_not_echo_request(self):
        with patch.object(self.client.session, 'request', side_effect=requests.ConnectionError('private query')):
            with self.assertRaises(RahkaranNetworkError) as raised:
                self.client.register_sales_order({})
        self.assertNotIn('private query', str(raised.exception))
