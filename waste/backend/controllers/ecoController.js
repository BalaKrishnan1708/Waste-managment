// controllers/ecoController.js
exports.registerUser = (req, res) => {
  const { username, password } = req.body;
  // Simple log (for testing)
  console.log(`User Registered: ${username}`);
  res.status(200).json({ message: 'User Registered Successfully!' });
};
