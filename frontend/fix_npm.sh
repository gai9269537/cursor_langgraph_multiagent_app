#!/bin/bash
# Fix npm cache permission issues and install dependencies

echo "🔧 Fixing npm cache and installing dependencies..."

# Fix npm cache permissions
echo "1. Cleaning npm cache..."
npm cache clean --force

# Fix npm cache directory permissions
if [ -d "$HOME/.npm" ]; then
    echo "2. Fixing npm cache directory permissions..."
    sudo chown -R $(whoami) ~/.npm
fi

# Remove node_modules and package-lock.json if they exist
echo "3. Cleaning up existing installations..."
rm -rf node_modules package-lock.json

# Install dependencies
echo "4. Installing dependencies (this may take a few minutes)..."
npm install

echo "✅ Done! You can now run 'npm start'"

