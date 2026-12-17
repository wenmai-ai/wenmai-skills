#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_category_lookup` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_category_lookup.py',
        path='/keepa/keepa-category-lookup',
        required_fields=['domain', 'category'],
        sample_params={'domain': 1, 'parents': 1, 'category': '172282'},
    )
