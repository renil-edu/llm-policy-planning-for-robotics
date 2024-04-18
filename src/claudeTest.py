import anthropic

client = anthropic.Client(api_key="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")

prompt = "Can you explain step by step how to make a peanut butter and jelly sandwich?"

response = client.messages.create(
    model="claude-2.1",
	max_tokens=1024,
    messages=[
        {"role": "user", "content": prompt} # <-- user prompt
    ]
)

print(response.content[0].text)