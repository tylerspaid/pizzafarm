const express = require('express');
const { queryResponse } = require('../responses');

const router = express.Router();


router.post('/customers', async (req, res) => {
    const { first_name, last_name } = req.body;

    const text = `
        INSERT INTO customers (first_name, last_name)
        VALUES ($1, $2)
        RETURNING *;
    `;

    const values = [
        first_name,
        last_name
    ];

    return queryResponse(res, text, values, 201);
});


// TODO: Existing customer selection

// TODO: Customer information retrieval

// TODO: Customer information modification

// TODO: Payment information (future)


module.exports = router;