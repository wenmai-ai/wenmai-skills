#!/usr/bin/env python3
"""Call one fixed Wenmai GEEKBI Temu standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='review_search.py',
        path='/geekbi/temu-review-search',
        required_fields=['goodsId', 'page', 'size'],
        sample_params={'goodsId': '606320061173122', 'siteId': 48, 'page': 1, 'size': 10, 'order': 'desc'},
    )
