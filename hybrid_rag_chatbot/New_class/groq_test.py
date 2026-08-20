from Project.New_class.groq_test import Groq

client = Groq(api_key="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")
completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
      {
        "role": "user",
        "content": "Hello"
      }
    ],
    temperature=1,
    max_completion_tokens=1024,
    top_p=1,
    stream=True,
    stop=None
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")

print(completion)
