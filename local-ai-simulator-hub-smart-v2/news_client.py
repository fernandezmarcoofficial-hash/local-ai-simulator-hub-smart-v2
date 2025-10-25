cat > api_clients/news_client.py <<'EOF'
def get_news_data():
    return {
        "source": "news_mock",
        "headlines": [
            "Philippine Cyber Initiative launches local AI training hub.",
            "New space mission aims for lunar orbit success.",
            "Global tech conference focuses on open-source innovation.",
        ],
        "timestamp": "2025-10-26T00:00:00Z",
        "mock_data": True
    }
EOF

