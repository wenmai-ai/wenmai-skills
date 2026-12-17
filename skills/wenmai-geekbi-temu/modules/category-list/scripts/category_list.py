#!/usr/bin/env python3
"""Call one fixed Wenmai GEEKBI Temu standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='category_list.py',
        path='/geekbi/temu-category-list',
        required_fields=[],
        sample_params={'parentCatId': 0},
    )
