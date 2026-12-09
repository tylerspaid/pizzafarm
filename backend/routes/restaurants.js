const express = require('express');
const { queryResponse } = require('../responses');

const router = express.Router();


router.post('/restaurants', async (req, res) => {
    const { phone_number, street, city, state, postal_code } = req.body;

    const text = `
        INSERT INTO restaurants (phone_number, street, city, state, postal_code)
        VALUES ($1, $2, $3, $4, $5)
        RETURNING *;
    `;

    return queryResponse(res, text, [phone_number, street, city, state, postal_code], 201);
});


// TODO: Restaurant retrieval
/
// TODO: Restaurant information modification

// TODO: Restaurant operational information


module.exports = router;