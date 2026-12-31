import requests

def choose_route(text: str) -> str:
    r = requests.post(
        "http://localhost:11434/v1/systemone",   # Ollama's endpoint for decision models
        json={
            "model": "laya",
            "state": text,                       # the thing to judge
            "questions": {
                "route": {                       # a name we picked
                    "type": "choice",            # pick one option
                    "instructions": "Which kind of task is this?",
                    "criteria": {                # option name: description
                        "simple": "Greetings, small talk, short facts, device status such as battery",
                        "complex": "Coding, debugging, maths, planning, detailed explanations",
                    },
                }
            },
        },
        timeout=60,
    )
    r.raise_for_status()                         # stop on an HTTP error
    answer = r.json()["answers"]["route"]
    print(f"[router] {answer['choice']} {answer['probabilities']}")

    if answer["confidence"] < 0.5:               # unsure: use the big model
        return "complex"
    return answer["choice"]