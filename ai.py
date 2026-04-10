import requests

def generate_complaint_help(product):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": f"How to write a complaint for a defective {product}?",
            "stream": False
        }
    )

    data = response.json()
    return data.get('response', 'No response from AI')