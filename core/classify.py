from brain.classifier import classify
import json
def sort(user_input: str) -> dict:
    descision = classify(user_input)
    descision = json.loads(descision)
    return descision
