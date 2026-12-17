#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_seller_info` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_seller_info.py',
        path='/keepa/keepa-seller-info',
        required_fields=['domain', 'seller'],
        sample_params={'domain': 1, 'seller': 'ATVPDKIKX0DER'},
    )
