const express = require('express');
const app = express();
const ecoRoutes = require('./routes/ecoroutes');

// Middleware
app.use(express.json());

// Routes
app.use('/api', ecoRoutes);

// Default Route
app.get('/', (req, res) => {
  res.send('Server is Running!');
});

// Start Server
app.listen(5000, () => {
  console.log('Server is running on port 5000');
});
