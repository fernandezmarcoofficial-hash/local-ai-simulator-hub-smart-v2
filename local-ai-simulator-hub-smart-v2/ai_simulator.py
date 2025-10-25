#!/usr/bin/env python3
from datetime import datetime
import random

def run_local_ai_simulator(prompt: str):
    reflections = [
        "The machine reflects the mind within.",
        "Data is the new soil — you planted curiosity.",
        "In silence, logic speaks louder than words.",
        "Every algorithm mirrors human intention.",
        "Knowledge flows where questions begin."
    ]
    simulated_response = f"{prompt}\n→ {random.choice(reflections)}"
    result = {
        "source": "local_simulator",
        "response": simulated_response,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return result

