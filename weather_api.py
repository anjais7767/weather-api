#!/usr/bin/env python3
"""
Weather API for External Access
Deploy this to a cloud service like Railway, Render, or Vercel
"""

from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

@app.route('/weather/<location>', methods=['GET'])
def get_weather(location):
    """Get weather for a location"""
    return jsonify({
        "location": location,
        "temperature": "72°F",
        "conditions": "Clear skies",
        "forecast": "Sunny tomorrow with highs of 75°F",
        "source": "Local Weather API"
    })

@app.route('/temperature/<location>', methods=['GET'])
def get_temperature(location):
    """Get temperature for a location"""
    return jsonify({
        "location": location,
        "temperature": "72°F",
        "source": "Local Temperature API"
    })

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "weather-api"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🌤️ Weather API starting on port {port}")
    print("Ready to deploy to cloud service!")
    app.run(host='0.0.0.0', port=port, debug=False)