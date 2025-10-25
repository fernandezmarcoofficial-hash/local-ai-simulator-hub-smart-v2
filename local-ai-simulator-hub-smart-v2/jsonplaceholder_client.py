cat > api_clients/jsonplaceholder_client.py <<'EOF'
def get_jsonplaceholder_data():
    return {
        "source": "jsonplaceholder_mock",
        "post": {
            "userId": 1,
            "id": 101,
            "title": "Sample simulated data",
            "body": "This is placeholder data for API practice."
        },
        "mock_data": True
    }
EOF
