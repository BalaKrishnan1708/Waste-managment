const express = require('express');
const router = express.Router();
const ecoController = require('../controllers/ecoController');

// Route
router.post('/register', ecoController.registerUser);

module.exports = router;
