import openai_secret_manager
import openai

# Authenticate with the OpenAI API
with open("API_KEY.txt", "r") as f:
    api_key = f.read().strip()
    
openai.api_key = api_key

def generatePrompt(promptArg):
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=promptArg,
        max_tokens=2048,
        n=1,
        stop=None,
        temperature=1.0,
    )
    
    output = response.choices[0].text.strip()
    return output