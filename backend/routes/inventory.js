const express = require('express');
const { queryResponse } = require('../responses');

const router = express.Router();

router.get('/inventory/current', async (req, res) => {
    const { restaurant_id } = req.body;
    const text = `
        SELECT
            inventory_id,
            amount
        FROM inventory
        WHERE restaurant_id = $1
        RETURNING *;
    `;

    return queryResponse(res, text, 201);
});


module.exports = router;