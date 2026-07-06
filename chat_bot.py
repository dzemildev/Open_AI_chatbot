from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

def upit_openAI(prompt):
    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )
    return response.output_text

while(True):
    user_prompt = input("Korisnik: ")
    if user_prompt == 'dovidjenja' or user_prompt == 'zavrseno':
        break
    response = upit_openAI(user_prompt)
    print(response)