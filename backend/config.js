module.exports = {
    PORT: 3000,

    DB_CONFIG: {
        host: 'db',
        user: process.env.DB_USER,
        password: process.env.DB_PASSWORD,
        database: process.env.DB_NAME,
        port: 5432,
        max: 20
    }
};