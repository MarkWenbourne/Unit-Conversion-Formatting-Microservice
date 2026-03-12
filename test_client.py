import json
import requests

BASE_URL = 'http://127.0.0.1:5004'

def show(label, resp):
    print(f'=== {label} ===')
    print('Status:', resp.status_code)
    print(json.dumps(resp.json(), indent=2))

convert_payload = {'value': 25, 'fromUnit': 'celsius', 'toUnit': 'fahrenheit'}
format_payload = {'value': 87.2567, 'precision': 2, 'suffix': '%'}
bad_payload = {'value': 10, 'fromUnit': 'celsius', 'toUnit': 'meters'}

show('Convert', requests.post(f'{BASE_URL}/convert', json=convert_payload, timeout=2))
show('Format', requests.post(f'{BASE_URL}/format', json=format_payload, timeout=2))
show('Invalid Request', requests.post(f'{BASE_URL}/convert', json=bad_payload, timeout=2))
