#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='search_products.py',
        path='/damai/search-products',
        required_fields=[],
        sample_params={'market_code': 'MLM', 'category_id': 'MLM190880', 'page': 1, 'limit': 1},
    )
