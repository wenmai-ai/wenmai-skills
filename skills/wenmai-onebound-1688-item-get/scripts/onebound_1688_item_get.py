#!/usr/bin/env python3
"""Call the fixed Wenmai Onebound 1688 product-details endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='onebound_1688_item_get.py',
        path='/onebound/1688-item-get',
        required_fields=['num_iid'],
        sample_params={'num_iid': '610947572360', 'sales_data': 1, 'agent': 1},
        validation_rules={
            'enums': {'cache': ['yes', 'no'], 'result_type': ['json', 'jsonu'], 'lang': ['cn', 'en', 'ru'], 'sales_data': [0, 1], 'agent': [0, 1]},
            'types': {'num_iid': 'string', 'sales_data': 'integer', 'agent': 'integer', 'cache': 'string', 'result_type': 'string', 'lang': 'string'},
        },
    )
