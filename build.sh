#!/usr/bin/env bash
# Build script for Render deployment

set -e

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Setting up database..."
python seed.py

echo "Running migrations..."
python add_admin_column.py

echo "Build completed!"
