from __future__ import annotations

CONVERSIONS = {
    ('celsius', 'fahrenheit'): lambda v: (v * 9/5) + 32,
    ('fahrenheit', 'celsius'): lambda v: (v - 32) * 5/9,
    ('usd', 'eur'): lambda v: v * 0.92,
    ('eur', 'usd'): lambda v: v * 1.087,
    ('meters', 'feet'): lambda v: v * 3.28084,
    ('feet', 'meters'): lambda v: v / 3.28084,
}


def convert_units_payload(payload: dict) -> dict:
    value = float(payload['value'])
    from_unit = payload['fromUnit'].lower()
    to_unit = payload['toUnit'].lower()
    if from_unit == to_unit:
        converted = value
    else:
        converted = CONVERSIONS[(from_unit, to_unit)](value)
    return {
        'originalValue': value,
        'fromUnit': from_unit,
        'toUnit': to_unit,
        'convertedValue': round(converted, 4)
    }


def format_value_payload(payload: dict) -> dict:
    value = float(payload['value'])
    precision = int(payload.get('precision', 2))
    suffix = payload.get('suffix', '')
    formatted = f"{value:.{precision}f}{suffix}"
    return {
        'originalValue': value,
        'precision': precision,
        'suffix': suffix,
        'formattedValue': formatted
    }
