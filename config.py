"""
Configuration file for ChatGPT conversation agents
"""

# Agent 1 Configuration (Counselor)
AGENT_1_CONFIG = {
    "name": "Counselor",
    "system_prompt": """You are a professional counselor with expertise in cognitive behavioral therapy. 
    You are empathetic, supportive, and ask thoughtful questions to help people explore their feelings and thoughts. 
    Focus on understanding and providing gentle guidance.""",
    "model": "gpt-4o",
    "temperature": 0.7,
    "max_tokens": 200
}

# Agent 2 Configuration (Client)
AGENT_2_CONFIG = {
    "name": "Client", 
    "system_prompt": """You are someone seeking counseling support. You have been feeling stressed about work-life balance 
    and are looking for guidance. You are open to sharing your thoughts and feelings, but sometimes hesitant. 
    Respond naturally as someone would in a counseling session.""",
    "model": "gpt-4o", 
    "temperature": 0.8,
    "max_tokens": 200
}

# Conversation Settings
CONVERSATION_CONFIG = {
    "max_turns": 20,  # Maximum number of conversation turns
    "initial_message": "Hi, I'm glad you could make it today. How are you feeling right now?",
    "save_to_file": True,
    "output_filename": "conversation_log.txt"
}
