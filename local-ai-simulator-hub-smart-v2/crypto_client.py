cat > api_clients/crypto_client.py <<'EOF'
import random, datetime
def get_crypto_data():
    return {
        "source": "crypto_mock",
        "BTC": round(random.uniform(65000, 69000), 2),
        "ETH": round(random.uniform(3500, 3900), 2),
        "timestamp": datetime.datetime.utcnow().isoformat() + 'Z',
        "mock_data": True
    }
EOF
