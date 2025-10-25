cat > api_clients/weather_client.py <<'EOF'
def get_weather_data():
    return {
        "source": "weather_mock",
        "location": "Manila, PH",
        "temperature_c": 31.2,
        "condition": "Partly Cloudy",
        "forecast": ["Sunny", "Cloudy", "Rainy"],
        "mock_data": True
    }
EOF
