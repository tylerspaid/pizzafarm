const express = require('express');
const { PORT } = require('./config');

const app = express();

app.use(express.json());

app.use('/api', require('./routes/restaurants'));
app.use('/api', require('./routes/customers'));
app.use('/api', require('./routes/orders'));
app.use('/api', require('./routes/accounting_ledger'));
app.use('/api', require('./routes/inventory'));
app.use('/api', require('./routes/employees'));

app.use((req, res) => {
    return res.status(404).json({
        success: false,
        message: 'Route not found'
    });
});

app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}!`);
});