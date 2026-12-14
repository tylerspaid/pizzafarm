import accounting_ledger_api

def submit_transaction(transaction_reference):
    return {
        "restaurant_id": transaction_reference["restaurant_id"],
        "transaction_amount": transaction_reference["amount"],
        "memo": transaction_reference["memo"]
    }

