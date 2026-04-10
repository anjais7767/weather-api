# Weather API Setup

## Start the API Server

```bash
cd /Users/anand/Documents/local
source .venv/bin/activate
python weather_api.py
```

The server will run on http://localhost:5000

## Test the API

```bash
# Get weather
curl http://localhost:5000/weather/NewYork

# Get temperature
curl http://localhost:5000/temperature/London

# Health check
curl http://localhost:5000/health
```

## Use with Claude

Tell Claude: "There's a weather API running on localhost:5000. You can call these endpoints to get weather data."

Claude can then make HTTP requests to get weather information!