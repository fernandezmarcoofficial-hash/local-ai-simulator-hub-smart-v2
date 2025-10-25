cat > api_clients/spacex_client.py <<'EOF'
def get_spacex_data():
    return {
        "source": "spacex_mock",
        "latest_mission": "Starlink-47",
        "launch_date": "2025-10-20",
        "success": True,
        "rocket": "Falcon 9",
        "mock_data": True
    }
EOF
