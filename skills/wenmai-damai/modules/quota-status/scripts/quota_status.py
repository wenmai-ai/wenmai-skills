#!/usr/bin/env python3
"""Call one fixed Wenmai DAMAI standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='quota_status.py',
        path='/damai/quota-status',
        required_fields=[],
        sample_params={},
    )
