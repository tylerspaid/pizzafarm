from api import api_request

def submit_transaction(transaction):
    payload = {
        "restaurant_id": transaction["restaurant_id"],
        "transaction_amount": transaction["transaction_amount"],
        "memo": transaction["memo"]
    }

    return api_request(
        "POST",
        "accounting_ledger",
        payload=payload
    )