const express = require('express');
const { queryResponse } = require('../responses');

const router = express.Router();


router.post('/accounting_ledger', async (req, res) => {
    const { restaurant_id, transaction_amount, balance, memo } = req.body;
                /* FIX THIS REPETITION^^??*/
            /* vvv pass this via python?? */
    const text = `
        WITH last_transaction AS (
            SELECT
                transaction_id,
                current_balance
            FROM accounting_ledger
            WHERE restaurant_id = $1
            ORDER BY transaction_id DESC
            LIMIT 1
        )
        INSERT INTO accounting_ledger (
            previous_transaction_id,
            restaurant_id,
            transaction_amount,
            previous_balance,
            current_balance,
            memo
        )
        VALUES (
            (SELECT transaction_id
            FROM last_transaction
            ) previous_transaction_id,
            $1,
            $2,
            (SELECT current_balance
            FROM last_transaction) + $2
            current_balance,
            $3)
        RETURNING *;
    `;

    return queryResponse(res, text, [restaurant_id, transaction_amount, balance, memo], 201);
});

module.exports = router;