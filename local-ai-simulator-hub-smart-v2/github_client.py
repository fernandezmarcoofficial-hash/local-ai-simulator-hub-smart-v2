cat > api_clients/github_client.py <<'EOF'
def get_github_data():
    return {
        "source": "github_mock",
        "repository": "mafeinnvions/local-ai-simulator-hub",
        "stars": 42,
        "forks": 7,
        "language": "Python",
        "last_commit": "2025-10-24T12:30:00Z",
        "mock_data": True
    }
EOF

