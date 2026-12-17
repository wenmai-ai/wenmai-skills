#!/usr/bin/env python3
"""Call the fixed Wenmai SIF `ping` standard API endpoint."""

from _wenmai_api import run_api


if __name__ == "__main__":
    run_api(
        script_name='ping.py',
        path='/sif/ping',
        required_fields=[],
        sample_params={},
    )
