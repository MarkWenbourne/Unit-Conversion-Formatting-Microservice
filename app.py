from __future__ import annotations

from flask import Flask, jsonify, request

from engine import convert_units_payload, format_value_payload
from schemas import validate_request

app = Flask(__name__)


@app.get('/health')
def health():
    return jsonify({'status': 'ok'}), 200


@app.post('/convert')
def convert():
    payload = request.get_json(silent=True)
    ok, result = validate_request('convert', payload)
    if not ok:
        return jsonify(result), 400
    return jsonify(convert_units_payload(result)), 200


@app.post('/format')
def format_value():
    payload = request.get_json(silent=True)
    ok, result = validate_request('format', payload)
    if not ok:
        return jsonify(result), 400
    return jsonify(format_value_payload(result)), 200


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5004, debug=True)
