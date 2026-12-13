import accounting_ledger_api

def submit_transaction(transaction_reference):
    return {
        "restaurant_id": transaction_reference["restaurant_id"],
        "transaction_amount": config.FUND_RESTAURANT_VALUE, #hardcode this?
        "memo": config.FUND_RESTAURANT_MEMO #should this just be hardcoded?
 
    }

