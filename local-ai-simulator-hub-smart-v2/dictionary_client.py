cat > api_clients/dictionary_client.py <<'EOF'
import random
WORDS = {
    "serendipity": "the occurrence of events by chance in a happy or beneficial way",
    "ubuntu": "a quality that includes the essential human virtues; compassion and humanity",
    "luminary": "a person who inspires or influences others",
    "zenith": "the time at which something is most powerful or successful",
}
def get_dictionary_data():
    word, meaning = random.choice(list(WORDS.items()))
    return {
        "source": "dictionary_mock",
        "word": word,
        "definition": meaning,
        "mock_data": True
    }
EOF
