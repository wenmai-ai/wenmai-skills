#!/usr/bin/env python3
"""Call the fixed Wenmai Onebound 1688 product-search endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='onebound_1688_item_search.py',
        path='/onebound/1688-item-search',
        required_fields=['q'],
        sample_params={'q': '女装', 'cat': '0', 'page': 1, 'start_price': 0, 'end_price': 0, 'page_size': 40, 'seller_info': 'no'},
        validation_rules={
            'enums': {'cache': ['yes', 'no'], 'result_type': ['json', 'jsonu'], 'lang': ['cn', 'en', 'ru'], 'sort': ['bid', '_bid', '_sale', '_credit'], 'seller_info': ['yes', 'no']},
            'types': {'q': 'string', 'start_price': 'number|string', 'end_price': 'number|string', 'page': 'integer', 'cat': 'string', 'discount_only': 'string', 'sort': 'string', 'page_size': 'integer', 'seller_info': 'string', 'nick': 'string', 'ppath': 'string', 'imgid': 'string', 'filter': 'string', 'cache': 'string', 'result_type': 'string', 'lang': 'string'},
            'minimums': {'page': 1},
        },
    )
