#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_lightning_deals` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_lightning_deals.py',
        path='/keepa/keepa-lightning-deals',
        required_fields=['domain'],
        sample_params={'asin': 'B08GHW4TBS', 'domain': 1},
    )
