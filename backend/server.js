const express = require('express');
const app = express();
const PORT = 3000;
const { Pool } = require('pg')
const pool = new Pool({
    host: 'db',
    user: 'postgres',
    password: 'hello',
    database: 'pizzafarm',
    port: 5432,
    max: 20
})

app.use(express.json());
app.listen(PORT, () => {
    console.log("Server is running on port 3000!");
});

app.post('/api/restaurants', async (req, res) => {
    const { name } = req.body;

    const text = `INSERT INTO restaurants (name)
                    VALUES ($1)
                    RETURNING *;
    `;

    try {
        const response = await pool.query(text, [name])
        if (response.rows.length > 0) {
            return res.status(201).json({
                success: true,
                data: response.rows
            });
        } else {
            return res.status(404).json({
                success: false,
                message: "No records found"
            });
        }
    }   catch (error) {
        console.error(error);
        res.status(500).json({
            success: false,
            error: `There was an error in app.post /api/restaurants`
        });
    }
});

app.post('/api/customers', async (req, res) => {
    const { first_name, last_name } = req.body;

    const text = `INSERT INTO customers (first_name, last_name)
                    VALUES ($1, $2)
                    RETURNING *;
    `;

    try {
        const response = await pool.query(text, [
            first_name,
            last_name
        ])
        if (response.rows.length > 0) {
            return res.status(201).json({
                success: true,
                data: response.rows
            });
        } else {
            return res.status(404).json({
                success: false,
                message: "No records found"
            });
        }
    }   catch (error) {
        console.error(error);
        res.status(500).json({
            success: false,
            error: `There was an error in app.post /api/restaurants`
        });
    }
});