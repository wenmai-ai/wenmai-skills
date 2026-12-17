#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='industry_overview.py',
        path='/damai/industry-overview',
        required_fields=['category_id'],
        sample_params={'market_code': 'MLM', 'category_id': 'MLM190880'},
    )
