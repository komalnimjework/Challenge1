import openai

openai.api_key = "YOUR_API_KEY"

def generate_question(context):
    prompt = f"""
    You are an AI interviewer.
    Based ONLY on the following project content, ask one technical interview question.

    Content:
    {context}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
