const express = require('express');
const { queryResponse } = require('../responses');

const router = express.Router();

router.get('/restaurant_inventory/current', async (req, res) => {
    const { restaurant_id } = req.query;

    const text = `
        SELECT
            inventory_id,
            amount
        FROM restaurant_inventory
        WHERE restaurant_id = $1;
    `;

    return queryResponse(res, text, [ restaurant_id ], 200);
});

router.post('/restaurant_inventory/initialize', async (req, res) => {
    const { restaurant_id } = req.body;

    const text = `
        INSERT INTO restaurant_inventory(restaurant_id, inventory_id)
        SELECT
            $1,
            inventory_id
        FROM inventory
        RETURNING *;
    `;

    return queryResponse(res, text, [ restaurant_id ], 201);
});


module.exports = router;

router.post('/restaurant_inventory/stock', async (req, res) => {
    const { restaurant_id, requirements } = req.body;

    const text = `
        UPDATE restaurant_inventory i
        SET
            amount = i.amount + (value ->> 'j.amount')::integer
        FROM jsonb_each($2::jsonb) j
        WHERE restaurant_id = $1, i.inventory_id = j.key
        RETURNING *;
    `;

    return queryResponse(
        res,
        text,
        [restaurant_id, JSON.stringify(requirements)],
        200
    );
});