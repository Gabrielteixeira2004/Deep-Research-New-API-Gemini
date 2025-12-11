import time
from google import genai

from utils import authenticate_load_env

# Authenticate and load environment variables
authenticate_load_env()

# Initialize the GenAI client
client = genai.Client() 

# 1. Start the Deep Research Agent
# This initiates a background research task using the 'deep-research-pro-preview-12-2025' agent.
initial_interaction = client.interactions.create(
    input="Research the history of the Google TPUs with a focus on 2025 and 2026.",
    agent="deep-research-pro-preview-12-2025",
    background=True
)

print(f"Research started. Interaction ID: {initial_interaction.id}")

# 2. Poll for results
# The research process runs in the background, so we poll for completion.
while True:
    interaction = client.interactions.get(initial_interaction.id)
    print(f"Status: {interaction.status}")

    # Check if the research is completed
    if interaction.status == "completed":
        # Print the final report result
        print("\nFinal Report:\n", interaction.outputs[-1].text)
        break
    # Check for failure or completion (redundant check for 'completed' but safe)
    elif interaction.status in ["failed", "completed"]:
        print(f"Failed with status: {interaction.status}")
        break
    
    # Wait for 10 seconds before polling again to avoid rate limits or excessive API calls
    time.sleep(10)