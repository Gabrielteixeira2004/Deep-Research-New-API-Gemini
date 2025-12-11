from google import genai

from utils import authenticate_load_env

# Authenticate and load environment variables
authenticate_load_env()

# Initialize the GenAI client
client = genai.Client()

# interact with a standard model (not deep research)
# This sends a simple prompt to the 'gemini-3-pro-preview' model.
interaction =  client.interactions.create(
    model="gemini-3-pro-preview",
    input="Tell me a short joke about programming."
)

# Print the model's response
print(interaction.outputs[-1].text)