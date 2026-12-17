#!/usr/bin/env python3
"""Call one fixed Wenmai GEEKBI Temu standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='goods_raw_detail.py',
        path='/geekbi/temu-goods-raw-detail',
        required_fields=['goodsId'],
        sample_params={'goodsId': '606320061173122'},
    )
