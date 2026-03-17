from agents import Agent
from brain import think
import random
import time

# Create agents
agents = [
    Agent("Alex", "curious and smart"),
    Agent("Riya", "funny and talkative"),
    Agent("Zayn", "serious and logical")
]

# Starting message
conversation = "Hello everyone!"

print("🤖 AI World Started...\n")

# Simulation loop
for step in range(10):
    speaker = random.choice(agents)
    
    try:
        reply = think(speaker, conversation)
    except Exception as e:
        print("Error:", e)
        break
    
    print(f"{speaker.name}: {reply}\n")
    
    # Save memory
    for agent in agents:
        agent.remember(f"{speaker.name}: {reply}")
    
    # Next message becomes current conversation
    conversation = reply
    
    time.sleep(2)

print("🛑 Simulation Ended")
