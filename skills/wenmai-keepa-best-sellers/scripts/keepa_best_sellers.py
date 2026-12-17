#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_best_sellers` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_best_sellers.py',
        path='/keepa/keepa-best-sellers',
        required_fields=['domain', 'category'],
        sample_params={'domain': 1, 'category': '166099011'},
    )
