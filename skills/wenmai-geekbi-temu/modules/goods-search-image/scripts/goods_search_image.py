#!/usr/bin/env python3
"""Call one fixed Wenmai GEEKBI Temu standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='goods_search_image.py',
        path='/geekbi/temu-goods-search-image',
        required_fields=['page', 'size'],
        sample_params={'file': 'https://img.kwcdn.com/product/fancy/762b5d59-7ac8-4b46-a0b7-0de05c5e0c9f.jpg', 'siteId': 48, 'page': 1, 'size': 10},
    )
