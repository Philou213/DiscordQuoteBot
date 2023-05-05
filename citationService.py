import openai_secret_manager
import openai

# Authenticate with the OpenAI API
with open("API_KEY.txt", "r") as f:
    api_key = f.read().strip()
    
openai.api_key = api_key

# Set up the prompt and generate the response
PROMPT = "Peux-tu me donner une citation véridique en français, accompagnée de sa source ? Veille à ne me donner que la citation et l'auteur. Si l'auteur est inconnu ou n'est pas mentionné, écris simplement 'Auteur inconnu'. La citation doit être affichée sous le format suivant : Citation - auteur."

# Use the OpenAI API
response = openai.Completion.create(
    engine="text-davinci-002",
    prompt=PROMPT,
    max_tokens=2048,
    n=1,
    stop=None,
    temperature=0.5,
)

# Parse the generated response and extract the citation
generated_text = response.choices[0].text.strip()
split_text = generated_text.split(" - ")
citation = split_text[0].strip()
author = split_text[1].strip()

# Print the citation, author, and situation
print(citation)
print(author)
