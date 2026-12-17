#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='review_search.py',
        path='/damai/review-search',
        required_fields=['sku_id'],
        sample_params={'market_code': 'MLM', 'sku_id': 'MLM2382207885', 'page': 1, 'limit': 1},
    )
