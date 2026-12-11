# Rahkaran-SDK

![Animated service map of the Python client and Rahkaran ERP](docs/media/rahkaran-sdk.gif)

[4K motion graphic](docs/media/rahkaran-sdk.mp4) · [Renderer source](tools/render_hero.py)

[راهنمای فارسی](README.md) | Release candidate `1.1.0rc1` | [Changes](CHANGELOG.md)

A Python HTTP client for selected Rahkaran retail and logistics services, not a database driver. Built on [sdaryan's SDK at 50ba5cd](https://github.com/sdaryan/Rahkaran-SDK/tree/50ba5cd). Product, warehouse, stock and price requests were compared with [mmdmirh's implementation at d903785](https://github.com/mmdmirh/rahkaran-sdk/tree/d903785). This is neither an official SDK nor a drop-in replacement for `rahkaran_client`.

## Install and connect

Extract the source archive and open the directory containing `setup.py`. With Python 3.11:

```sh
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install .
```

To build a wheel locally, run `python -m pip wheel --no-deps . -w dist`. No PyPI release is assumed.

Set `RAHKARAN_URL` to your authorized HTTPS deployment URL, including its tenant path but excluding `/Services`. Set `RAHKARAN_COOKIES_JSON` to a JSON object containing active session cookies (shape: `{"cookie_name":"cookie_value"}`). Treat the values as passwords: never commit or log them.

```python
import json, os
from rahkaran_sdk import RahkaranClient

with RahkaranClient(os.environ['RAHKARAN_URL'],
                    cookies=json.loads(os.environ['RAHKARAN_COOKIES_JSON'])) as api:
    stores = api.get_warehouses()
    if stores:
        for product in api.iter_products(stores[0]['id'], page_size=100, limit=10):
            print(product.get('code'))
```

This does not write to the ERP. No visible stores means no output. For password login instead of cookies, review and install the optional helper below, then pass `username=...` and `password=...` from your secret store to the constructor:

```sh
python -m pip install git+https://github.com/mmdmirh/Rahkaran_login_webservice.git@8584f59c98a8dbadc7da739a966409a80a32e4ad
```

## Choose a method

- `get_retail_shops()` returns the service envelope. `get_warehouses()` flattens nested stores and adds `shop_id` and `shop_name`. A retail shop ID and a store ID are not interchangeable.
- `get_products(store_id, skip=0, take=50)` returns a raw page. `iter_products(store_id, page_size=100, offset=0, limit=None)` yields rows on demand. `offset` skips rows and `limit` caps output. A short page is not assumed to be the last; an empty page ends the scan. Failures propagate. `get_all_products(store_id)` still returns an in-memory list, as in sdaryan's SDK.
- `get_remaining(store_id, product_id, tracking_factor_id=None)` and `get_price(retail_shop_id, product_id, unit_id, customer_id=None, quantity=1)` use read-only POSTs. For multiple prices, `get_batch_prices(shop_id, items)` makes one request. Each row needs `productId` and `unitId`; `quantity` defaults to one and `itemId` to the product ID. These methods return the service response, not a scalar.
- `get_tracking_factors()` and `is_voucher_exists(voucher_id)` query logistics data. `get_customers` searches customers. `build_sales_order_document` constructs a local dictionary; `create_customer`, `register_invoice`, `register_sales_order` and `register_voucher` change ERP data. Adapt IDs and review the [legacy write examples](examples/) before running them on staging.

## Migration, failures and tests

The Python `skip/take` arguments are unchanged, but now map to `from/numberOfRecords` on the wire. Warehouses come from `shops?withStores=true`. Interpret price and stock response fields against your deployment. `max_retries` is the **total** attempt budget for GET connection errors (default three). Timeouts and POSTs are not replayed by the SDK retry loop. If a document submission loses its response, check the ERP before resubmitting.

`RahkaranAuthError` on 401/403: check session expiry and account permissions. `RahkaranTimeoutError` / `RahkaranNetworkError`: check the URL, network and timeout. `RahkaranServerError`: investigate the server. For internal CAs, point `REQUESTS_CA_BUNDLE` to your trusted PEM bundle instead of disabling TLS verification.

```sh
python -m unittest discover -s tests -v
```

HTTP exceptions report the status, not the ERP response body. A deployment URL must not contain user information, a query or a fragment. This restriction does not affect method-level query parameters.

Tests use mocked responses; no live deployment is certified. Before production, compare the stock and price of a known product with the ERP in staging. [Client source](rahkaran_sdk/client.py) · [Service paths](rahkaran_sdk/urls.py) · [Project license](LICENSE)
