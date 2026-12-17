#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_top_sellers` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_top_sellers.py',
        path='/keepa/keepa-top-sellers',
        required_fields=['domain'],
        sample_params={'domain': 1},
    )
