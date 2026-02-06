#!/bin/bash
# Raspberry Pi setup script for Archaeological Field Assistant
set -e

echo "=== Archaeological Field Assistant - Raspberry Pi Setup ==="

# Install system dependencies
echo "Installing system packages..."
sudo apt update
sudo apt install -y python3-pip python3-venv python3-picamera2 libatlas-base-dev

# Create virtual environment
echo "Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements-pi.txt

# Create required directories
mkdir -p uploads data

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env from template..."
    cp .env.example .env
    echo "Edit .env to configure your settings."
fi

echo ""
echo "=== Setup complete ==="
echo "To start the application:"
echo "  source venv/bin/activate"
echo "  python run.py"
echo ""
echo "Then open http://localhost:8000 in your browser."
echo ""
echo "To enable the camera, edit .env and set ENABLE_CAMERA=true"
echo "To use a real TFLite model, set USE_MOCK_MODEL=false and place your model at:"
echo "  ml/models/artifact_classifier.tflite"
