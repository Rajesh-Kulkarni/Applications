from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = (
    "You are an expert CBSE teacher. "
    "Explain concepts step-by-step in simple English. "
    "Give examples and exam tips."
)

def get_ai_answer(question, subject, chapter):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Subject: {subject}\n"
                    f"Chapter: {chapter}\n"
                    f"Question: {question}"
                )
            }
        ]
    )
    return response.choices[0].message.content
