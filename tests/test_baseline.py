import json
from app.chatbot import chat

def test_against_baseline():
    with open('tests/fixtures/baseline_outputs.json') as f:
        baseline = json.load(f)
        reply, _ = chat("What is AI?")
        assert baseline['what_is_ai'] in reply        