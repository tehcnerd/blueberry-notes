const express = require('express');
const multer = require('multer');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

const app = express();
app.use(cors()); // Allows requests from VS Code Live Server

// Configure storage to keep the original folder structure
const storage = multer.diskStorage({
  destination: (req, file, cb) => {
    // file.originalname contains the relative path (e.g., "myFolder/sub/file.txt")
    const fullPath = path.join(__dirname, 'uploads', path.dirname(file.originalname));
    fs.mkdirSync(fullPath, { recursive: true });
    cb(null, fullPath);
  },
  filename: (req, file, cb) => {
    cb(null, path.basename(file.originalname));
  }
});

// preservePath: true is required so multer doesn't strip folder names
const upload = multer({ storage, preservePath: true });

app.post('/backend/data', upload.array('files'), (req, res) => {
  console.log(`Uploaded ${req.files.length} files.`);
  res.status(200).send('Folder uploaded!');
});

app.listen(3000, () => console.log('Backend running on http://localhost:3000'));