#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='product_sales_trend.py',
        path='/damai/product-sales-trend',
        required_fields=['sku_id'],
        sample_params={'market_code': 'MLM', 'sku_id': 'MLM2382207885', 'days': 30},
    )
