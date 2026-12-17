#!/usr/bin/env python3
"""Call one fixed Wenmai GEEKBI Temu standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='mall_search.py',
        path='/geekbi/temu-mall-search',
        required_fields=['page', 'size'],
        sample_params={'keyword': 'phone', 'siteId': 48, 'page': 1, 'size': 20, 'sort': 'mallSold', 'order': 'desc'},
    )
