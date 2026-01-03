import openai


def evaluate_answer(context, answer):
    prompt = f"""
    Evaluate the student's answer.

    Context:
    {context}

    Answer:
    {answer}

    Score from 1 to 10 on:
    - Technical Depth
    - Clarity
    - Originality
    - Implementation Understanding

    Give short feedback.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
