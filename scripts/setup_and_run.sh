#!/bin/bash

# Set up a virtual environment
python -m venv venv

# Detect operating system and activate virtual environment accordingly
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" || "$OSTYPE" == "cygwin" ]]; then
    # Windows
    echo "Detected Windows environment"
    source venv/Scripts/activate
else
    # Linux/Ubuntu
    echo "Detected Linux/Ubuntu environment"
    source venv/bin/activate
fi

# Install required packages
pip install -r requirements.txt

# Run the Python script
python src/get_maps.py

# Deactivate the virtual environment
deactivate