#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='image_search.py',
        path='/damai/image-search',
        required_fields=[],
        sample_params={'market_code': 'MLM', 'image_url': 'https://http2.mlstatic.com/D_NQ_NP_752877-CBT98050360504_112025-O.webp', 'page': 1, 'limit': 2},
    )
