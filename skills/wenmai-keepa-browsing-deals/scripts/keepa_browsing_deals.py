#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_browsing_deals` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_browsing_deals.py',
        path='/keepa/keepa-browsing-deals',
        required_fields=['selection', 'selection.page', 'selection.domainId', 'selection.priceTypes[]', 'selection.sortType'],
        sample_params={'selection': {'page': 0, 'domainId': 1, 'sortType': 4, 'priceTypes': [0], 'deltaPercentRange': [20, 100]}},
    )
