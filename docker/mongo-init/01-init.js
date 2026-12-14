// MongoDB Initialization Script
// This script runs when the MongoDB container starts for the first time

// Switch to the application database
db = db.getSiblingDB('cats-vs-dogs');

// Create application user
db.createUser({
  user: 'appuser',
  pwd: 'apppassword123',
  roles: [
    { role: 'readWrite', db: 'cats-vs-dogs' }
  ]
});

// Create votes collection with validation
db.createCollection('votes', {
  validator: {
    $jsonSchema: {
      bsonType: 'object',
      required: ['option', 'timestamp'],
      properties: {
        option: {
          bsonType: 'string',
          enum: ['cats', 'dogs'],
          description: 'Must be either cats or dogs'
        },
        timestamp: {
          bsonType: 'date',
          description: 'Must be a date'
        }
      }
    }
  }
});

// Create indexes for better query performance
db.votes.createIndex({ option: 1 });
db.votes.createIndex({ timestamp: -1 });
db.votes.createIndex({ option: 1, timestamp: -1 });

// Insert some initial sample data (optional)
db.votes.insertMany([
  { option: 'cats', timestamp: new Date() },
  { option: 'dogs', timestamp: new Date() },
  { option: 'cats', timestamp: new Date() }
]);

print('MongoDB initialization completed successfully!');
print('Database: cats-vs-dogs');
print('Collections: votes');
print('Indexes created on: option, timestamp');