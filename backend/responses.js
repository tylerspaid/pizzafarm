const pool = require('./db');

async function queryResponse(
    res,
    text,
    values = [],
    status = 200
) {
    try {
        const result = await pool.query(text, values);

        return res.status(status).json({
            success: true,
            data: result.rows
        });

    } catch (error) {
        console.error(error);

        return res.status(500).json({
            success: false,
            message: 'Database operation failed'
        });
    }
}

module.exports = { queryResponse };