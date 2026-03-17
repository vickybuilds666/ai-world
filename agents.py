class Agent:
    def __init__(self, name, personality):
        self.name = name
        self.personality = personality
        self.memory = []

    # Save memory
    def remember(self, message):
        self.memory.append(message)

    # Get last few memories (context ke liye)
    def get_memory(self):
        return "\n".join(self.memory[-5:])

    # Agent info (debug ke liye)
    def info(self):
        return f"{self.name} ({self.personality})"
