from quickstart import simple_openai_query

try:
    print(simple_openai_query(user_prompt="How many planets are in the solar system?"))
except Exception as e:
    print("Something went wrong!")
    print(str(e))
finally:
    print("file ran")
