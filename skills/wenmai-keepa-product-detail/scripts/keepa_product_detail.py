#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa Product Finder standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_product_detail.py',
        path='/keepa/keepa-product-finder',
        required_fields=['domain', 'selection'],
        sample_params={
            'domain': 1,
            'selection': {
                'page': 0,
                'sort': [['current_SALES', 'asc']],
                'perPage': 50,
                'productType': [0],
                'current_SALES_lte': 1000,
            },
        },
    )
