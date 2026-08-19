import requests

transaction = {
    "step": 100,
    "type": "TRANSFER",
    "amount": 50000,
    "oldbalanceOrg": 100000,
    "newbalanceOrig": 50000,
    "oldbalanceDest": 10000,
    "newbalanceDest": 60000
}

response = requests.post(
    "http://127.0.0.1:5000/predict",
    json=transaction
)

print("Status code:", response.status_code)

print("Prediction result:")
print(response.json())