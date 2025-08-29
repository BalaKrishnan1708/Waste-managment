const db = require('../config/db');

const EcoUser = {
  create: (userData, callback) => {
    const sql = 'INSERT INTO users (username, email, password) VALUES (?, ?, ?)';
    db.query(sql, [userData.username, userData.email, userData.password], callback);
  },

  findByEmail: (email, callback) => {
    const sql = 'SELECT * FROM users WHERE email = ?';
    db.query(sql, [email], callback);
  },

  getAll: (callback) => {
    const sql = 'SELECT * FROM users';
    db.query(sql, callback);
  }
};

module.exports = EcoUser;
