#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_category_search` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_category_search.py',
        path='/keepa/keepa-category-search',
        required_fields=['domain', 'term'],
        sample_params={'term': 'bottle', 'domain': 1},
    )
