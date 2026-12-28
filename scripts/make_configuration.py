#!/usr/bin/env python3
"""Writes the build configuration from the environment: API_ID and API_HASH come from the repository's secrets."""
import json
import os
import re
import sys

output, bundle_id, team_id = sys.argv[1:4]
api_id = os.environ.get('API_ID', '').strip()
api_hash = os.environ.get('API_HASH', '').strip()
if not re.fullmatch(r'[0-9]{4,12}', api_id):
    sys.exit('The TELEGRAM_API_ID secret is missing or is not a number.')
if not re.fullmatch(r'[0-9a-f]{32}', api_hash):
    sys.exit('The TELEGRAM_API_HASH secret is missing or is not 32 characters of 0-9 and a-f.')
with open(output, 'w') as file:
    json.dump({
        'bundle_id': bundle_id,
        'api_id': api_id,
        'api_hash': api_hash,
        'team_id': team_id,
        'is_internal_build': 'false',
        'is_appstore_build': 'false',
        'appstore_id': '0',
        'app_specific_url_scheme': 'tg',
        'premium_iap_product_id': '',
        'enable_siri': False,
        'enable_icloud': False,
        'sg_config': '',
    }, file)
print('Build configuration written')
