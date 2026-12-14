const express = require('express');
const mongoose = require('mongoose');
const os = require('os');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(express.json());
app.use(express.static('public'));

// MongoDB connection
const MONGODB_URI = process.env.MONGODB_URI || 'mongodb://mongodb:27017/cats-vs-dogs';

mongoose.connect(MONGODB_URI)
  .then(() => console.log('Connected to MongoDB'))
  .catch(err => console.error('MongoDB connection error:', err));

// Vote schema
const voteSchema = new mongoose.Schema({
  option: { type: String, required: true, enum: ['cats', 'dogs'] },
  timestamp: { type: Date, default: Date.now }
});

const Vote = mongoose.model('Vote', voteSchema);

// Health check endpoint
app.get('/healthz', (req, res) => {
  res.json({ 
    status: 'ok', 
    hostname: os.hostname(),
    timestamp: new Date().toISOString()
  });
});

// Readiness check
app.get('/readyz', async (req, res) => {
  try {
    await mongoose.connection.db.admin().ping();
    res.json({ 
      status: 'ready', 
      mongodb: 'connected',
      hostname: os.hostname()
    });
  } catch (error) {
    res.status(503).json({ 
      status: 'not ready', 
      mongodb: 'disconnected',
      error: error.message 
    });
  }
});

// API info
app.get('/api/info', (req, res) => {
  res.json({
    app: 'cats-vs-dogs-nodejs',
    version: process.env.APP_VERSION || '1.0.0',
    hostname: os.hostname(),
    platform: os.platform(),
    nodeVersion: process.version,
    uptime: process.uptime()
  });
});

// Get vote results
app.get('/api/results', async (req, res) => {
  try {
    const catVotes = await Vote.countDocuments({ option: 'cats' });
    const dogVotes = await Vote.countDocuments({ option: 'dogs' });
    const total = catVotes + dogVotes;
    
    res.json({
      results: { cats: catVotes, dogs: dogVotes },
      total,
      storage: 'mongodb',
      served_by: os.hostname()
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Cast a vote
app.post('/api/vote', async (req, res) => {
  try {
    const { option } = req.body;
    
    if (!option || !['cats', 'dogs'].includes(option)) {
      return res.status(400).json({ 
        error: 'Invalid option. Must be "cats" or "dogs"' 
      });
    }
    
    const vote = new Vote({ option });
    await vote.save();
    
    const catVotes = await Vote.countDocuments({ option: 'cats' });
    const dogVotes = await Vote.countDocuments({ option: 'dogs' });
    
    res.json({
      voted: option,
      results: { cats: catVotes, dogs: dogVotes },
      total: catVotes + dogVotes,
      storage: 'mongodb',
      served_by: os.hostname()
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Reset votes
app.post('/api/reset', async (req, res) => {
  try {
    await Vote.deleteMany({});
    res.json({ 
      message: 'Votes reset successfully',
      served_by: os.hostname()
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Serve frontend
app.get('/', (req, res) => {
  res.sendFile(__dirname + '/public/index.html');
});

// Start server
app.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 Cats vs Dogs Node.js app listening on port ${PORT}`);
  console.log(`Hostname: ${os.hostname()}`);
  console.log(`MongoDB: ${MONGODB_URI}`);
});