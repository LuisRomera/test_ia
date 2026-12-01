#!/usr/bin/env python3

import os
import logging

if __name__ == "__main__":
    log = logging.getLogger(__name__)
    log.info('hello')

    'hhhh'
    log.info("Environment variables:")
    for key, value in os.environ.items():
        log.info(f"{key}: {value}")
