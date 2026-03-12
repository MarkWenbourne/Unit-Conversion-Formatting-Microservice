# Unit Conversion & Formatting Microservice

## A) What this microservice does
This microservice converts numeric values between supported units and formats numeric values into readable strings. It is useful for applications that need consistent display of temperatures, currency, percentages, and measurements.

## How to run locally
```bash
python -m pip install -r requirements.txt
python app.py
```
In another terminal:
```bash
python test_client.py
```

## B) How to REQUEST data
### Endpoint 1
- Method: `POST`
- Path: `/convert`
- Content-Type: `application/json`

Required JSON fields:
- `value` (number)
- `fromUnit` (string)
- `toUnit` (string)

Supported conversion pairs:
- celsius ↔ fahrenheit
- usd ↔ eur
- meters ↔ feet

### Endpoint 2
- Method: `POST`
- Path: `/format`
- Content-Type: `application/json`

Required JSON fields:
- `value` (number)
- `precision` (integer, optional)
- `suffix` (string, optional)

### Example request
```python
import requests
payload = {"value": 25, "fromUnit": "celsius", "toUnit": "fahrenheit"}
resp = requests.post("http://127.0.0.1:5004/convert", json=payload, timeout=2)
print(resp.status_code, resp.json())
```

## C) How to RECEIVE data
Response type: JSON

### Example success response
```json
{
  "originalValue": 25.0,
  "fromUnit": "celsius",
  "toUnit": "fahrenheit",
  "convertedValue": 77.0
}
```

### Example error response
```json
{
  "errorCode": "INVALID_REQUEST",
  "message": "Unsupported conversion pair.",
  "details": {
    "supportedPairs": [["celsius", "fahrenheit"], ["eur", "usd"], ["fahrenheit", "celsius"], ["feet", "meters"], ["meters", "feet"], ["usd", "eur"]]
  }
}
```

## D) UML Sequence Diagram
```mermaid
sequenceDiagram
    actor Client
    participant MS as Unit Conversion & Formatting Microservice
    Client->>MS: POST /convert or /format with JSON payload
    MS->>MS: Validate payload and supported conversion or formatting options
    alt Valid request
        MS->>MS: Convert value or format value
        MS-->>Client: HTTP 200 + JSON response
    else Invalid request
        MS-->>Client: HTTP 400 + JSON error
    end
```
