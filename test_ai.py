import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "What is data analysis? Explain in two sentences."
        }
    ]
)

print(response["message"]["content"])