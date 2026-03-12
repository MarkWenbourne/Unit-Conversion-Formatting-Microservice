from __future__ import annotations

SUPPORTED = {
    ('celsius', 'fahrenheit'), ('fahrenheit', 'celsius'),
    ('usd', 'eur'), ('eur', 'usd'),
    ('meters', 'feet'), ('feet', 'meters')
}


def validate_request(endpoint: str, payload):
    if not isinstance(payload, dict):
        return False, error('Request body must be a JSON object.')

    if endpoint == 'convert':
        required = ['value', 'fromUnit', 'toUnit']
        missing = [field for field in required if field not in payload]
        if missing:
            return False, error('Missing required fields.', {'missing': missing})
        try:
            float(payload['value'])
        except (TypeError, ValueError):
            return False, error('value must be numeric.', {'field': 'value'})
        pair = (str(payload['fromUnit']).lower(), str(payload['toUnit']).lower())
        if pair[0] != pair[1] and pair not in SUPPORTED:
            return False, error('Unsupported conversion pair.', {'supportedPairs': [list(p) for p in sorted(SUPPORTED)]})
        return True, payload

    if endpoint == 'format':
        required = ['value']
        missing = [field for field in required if field not in payload]
        if missing:
            return False, error('Missing required fields.', {'missing': missing})
        try:
            float(payload['value'])
        except (TypeError, ValueError):
            return False, error('value must be numeric.', {'field': 'value'})
        if 'precision' in payload:
            try:
                p = int(payload['precision'])
                if p < 0 or p > 10:
                    raise ValueError
            except (TypeError, ValueError):
                return False, error('precision must be an integer between 0 and 10.', {'field': 'precision'})
        return True, payload

    return False, error('Unknown endpoint validation request.')


def error(message: str, details: dict | None = None):
    body = {'errorCode': 'INVALID_REQUEST', 'message': message}
    if details:
        body['details'] = details
    return body
