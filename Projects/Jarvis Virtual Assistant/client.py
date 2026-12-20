import requests

API_URL = "http://127.0.0.1:8080/v1/completions"

# Simple conversation memory
conversation = []

def ask_jarvis(user_input):
    # Add user input to conversation
    conversation.append({"role": "user", "content": user_input})

    # Build prompt with conversation
    prompt = ""
    for msg in conversation:
        if msg["role"] == "user":
            prompt += f"User: {msg['content']}\n"
        else:
            prompt += f"Jarvis: {msg['content']}\n"

    payload = {
        "model": "gpt-neo-125M",
        "prompt": prompt + "Jarvis:",
        "max_tokens": 150,
    }

    try:
        response = requests.post(API_URL, json=payload)
        data = response.json()

        jarvis_reply = data['choices'][0]['text'].strip()
        conversation.append({"role": "assistant", "content": jarvis_reply})
        return jarvis_reply
    except Exception as e:
        return f"Error: {str(e)}"

# Example usage
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    reply = ask_jarvis(user_input)
    print(f"Jarvis: {reply}")
