#!/bin/bash
# Installation script for TeamSync APK build environment

echo "Installing Buildozer..."
pip install buildozer

echo "Installing system dependencies..."
sudo apt update
sudo apt install -y build-essential git python3 python3-dev

echo "Setup complete! You can now run 'buildozer android debug' to build the APK."
