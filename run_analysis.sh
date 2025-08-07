#!/bin/bash

echo "🦠 COVID-19 Trends Visualization Project"
echo "========================================"
echo

echo "📦 Installing dependencies..."
pip install -r requirements.txt
echo

echo "🧪 Testing setup..."
python test_setup.py
echo

echo "📥 Downloading dataset (if needed)..."
python download_dataset.py
echo

echo "📊 Running analysis..."
python covid_trends_visualization.py
echo

echo "✅ Analysis complete! Check the generated files."
