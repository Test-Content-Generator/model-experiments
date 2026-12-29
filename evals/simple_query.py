import openai


def simple_openai_query(user_prompt: str) -> str:
    model = "gpt-6-luna"
    client = openai.OpenAI()
    response = client.responses.create(model=model, input=user_prompt)
    return response.output_text
