#!/usr/bin/env python3
"""Call the fixed Wenmai Keepa `keepa_graph_image` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='keepa_graph_image.py',
        path='/keepa/keepa-graph-image',
        required_fields=['domain', 'asin'],
        sample_params={'new': 1, 'asin': 'B08GHW4TBS', 'range': 90, 'width': 600, 'amazon': 1, 'domain': 1, 'height': 300, 'salesrank': 1},
    )
