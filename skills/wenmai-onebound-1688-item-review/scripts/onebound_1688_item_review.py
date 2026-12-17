#!/usr/bin/env python3
"""Call the fixed Wenmai Onebound 1688 product-reviews endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='onebound_1688_item_review.py',
        path='/onebound/1688-item-review',
        required_fields=['num_iid', 'user_id', 'nick'],
        sample_params={'num_iid': '612398037607', 'user_id': '3838217801', 'nick': '浙江祥珑科技', 'page': 1},
        validation_rules={
            'enums': {'cache': ['yes', 'no'], 'result_type': ['json', 'jsonu'], 'lang': ['cn', 'en', 'ru']},
            'types': {'num_iid': 'string', 'user_id': 'string', 'nick': 'string', 'page': 'integer', 'cache': 'string', 'result_type': 'string', 'lang': 'string'},
            'minimums': {'page': 1},
        },
    )
