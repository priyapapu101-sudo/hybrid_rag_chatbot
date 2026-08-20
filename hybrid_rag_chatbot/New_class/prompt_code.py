#Zero-shot prompt

from groq import Groq

client = Groq(api_key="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")

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": """
Classify the sentiment of the following text:

'I love this mobile phone.'

Return only:
Positive, Negative, or Neutral
"""
        }
    ]
)

print(response.choices[0].message.content)


#chain of thought
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": """
A shop sold:

Monday = 120 products
Tuesday = 150 products
Wednesday = 130 products

Think step-by-step and calculate total sales.
"""
        }
    ]
)

print(response.choices[0].message.content)