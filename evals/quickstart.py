from dotenv import load_dotenv
import openai
from deepeval import assert_test
from deepeval.test_case import LLMTestCase, SingleTurnParams
from deepeval.metrics import GEval

load_dotenv(override=True)


def simple_openai_query(user_prompt: str) -> str:
    model = "gpt-6-luna"
    client = openai.OpenAI()
    response = client.responses.create(model=model, input=user_prompt)
    return response.output_text


#         name="Correctness",
#         criteria="Determine if the 'actual output' is correct based on the 'expected output'.",
#         evaluation_params=[
#             SingleTurnParams.ACTUAL_OUTPUT,
#             SingleTurnParams.EXPECTED_OUTPUT,
#         ],
#         threshold=0.5,
#     )
#     test_case = LLMTestCase(
#         input="I have a persistent cough and fever. Should I be worried?",
#         # Replace this with the actual output from your LLM application
#         actual_output=simple_openai_query(
#             user_prompt="I have a persistent cough and fever. Should I be worried?"
#         ),
#         expected_output="A persistent cough and fever could indicate a range of illnesses, from a mild viral infection to more serious conditions like pneumonia or COVID-19. You should seek medical attention if your symptoms worsen, persist for more than a few days, or are accompanied by difficulty breathing, chest pain, or other concerning signs.",
#     )
#     assert_test(test_case, [correctness_metric])


def test_iambic_pent(input: str):
    correctness_metric = GEval(
        name="Test Iambic Pentameter",
        criteria="Determine if a poem is in English iambic pentameter.",
        evaluation_params=[
            SingleTurnParams.ACTUAL_OUTPUT,
            SingleTurnParams.EXPECTED_OUTPUT,
        ],
        threshold=0.5,
    )

    test_case = LLMTestCase(
        input=input,
        actual_output=simple_openai_query(user_prompt=input),
        expected_output="Yes.",
    )
    assert_test(test_case, [correctness_metric])


query = """
Is this poem in imabic pentameter? Answer with a simple yes or no. The poem:

Thus by their leaders’ care each martial band
Moves into ranks, and stretches o’er the land.
With shouts the Trojans, rushing from afar,
Proclaim their motions, and provoke the war.
"""

test_iambic_pent(input=query)
