import ChatGPTService

# Set up the prompt and generate the response
PROMPT = "Peux-tu me donner une citation véridique en français, accompagnée de sa source ? Veille à ne me donner que la citation et l'auteur. Si l'auteur est inconnu ou n'est pas mentionné, écris simplement 'Auteur inconnu'. La citation doit être affichée sous le format suivant : Citation - auteur."

# Use the OpenAI API
response = ChatGPTService.generatePrompt(PROMPT)

# Parse the generated response and extract the citation
split_text = response.split(" - ")
citation = split_text[0].strip()
author = split_text[1].strip()

# Print the citation, author, and situation
print(citation)
print(author)
