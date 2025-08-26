#!/usr/bin/env python3
"""
ChatGPT Conversation Script
This script creates two ChatGPT agents that can converse with each other
and records their conversation to a file.
Processes all client configurations from the summary folder.
"""

import os
import glob
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

# Fixed Counselor Configuration
AGENT_1_CONFIG = {
    "name": "Counselor",
    "system_prompt": """You are a supportive CBT therapist. Your role is to create a safe, empathetic space for your client. Encourage your client to identify strategies they can apply in real life. Keep the tone warm, collaborative, and non-judgmental.
    Focus on understanding and providing gentle guidance. Keep your responses complete and focused.
    Avoid prolonged back-and-forth goodbyes.""",
    "model": "gpt-4o-mini",
    "temperature": 0.7,
    "max_tokens": 400
}

class ChatGPTAgent:
    """A ChatGPT agent with its own personality and configuration"""
    
    def __init__(self, name, system_prompt, client, model="gpt-4o", temperature=0.7, max_tokens=200):
        self.name = name
        self.system_prompt = system_prompt
        self.client = client
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.conversation_history = [{"role": "system", "content": system_prompt}]
    
    def get_response(self, message):
        """Get a response from the ChatGPT agent"""
        # Add the incoming message to conversation history
        self.conversation_history.append({"role": "user", "content": message})
        
        try:
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=self.temperature,
                max_tokens=self.max_tokens
            )
            
            # Extract the response content
            assistant_message = response.choices[0].message.content
            
            # Check if response was truncated and warn if so
            if response.choices[0].finish_reason == 'length':
                print(f"⚠️  Warning: {self.name}'s response was truncated due to max_tokens limit")
            
            # Ensure the response is properly formatted and complete
            assistant_message = assistant_message.strip()
            
            # Add the response to conversation history
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except Exception as e:
            print(f"Error getting response from {self.name}: {e}")
            return f"[Error: {self.name} could not respond]"
    
    def reset_conversation(self):
        """Reset the conversation history while keeping the system prompt"""
        self.conversation_history = [{"role": "system", "content": self.system_prompt}]

class ConversationRecorder:
    """Records and manages the conversation between agents"""
    
    def __init__(self, filename=None, output_dir="output"):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        if filename:
            self.filename = os.path.join(output_dir, filename)
        else:
            self.filename = os.path.join(output_dir, f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        
        self.conversation_log = []
    
    def log_message(self, speaker, message):
        """Log a message to the conversation"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {speaker}: {message}"
        self.conversation_log.append(log_entry)
        print(log_entry)
        print("-" * 80)
    
    def save_conversation(self):
        """Save the conversation to a file"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as f:
                f.write(f"ChatGPT Conversation Log\n")
                f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 80 + "\n\n")
                
                for entry in self.conversation_log:
                    f.write(entry + "\n\n")
            
            print(f"\nConversation saved to: {self.filename}")
        except Exception as e:
            print(f"Error saving conversation: {e}")

def load_client_config(config_file_path):
    """Load a client configuration from a Python file."""
    try:
        # Read the config file content
        with open(config_file_path, 'r') as f:
            content = f.read()
        
        # Execute the config file to get the variables
        local_vars = {}
        exec(content, local_vars)
        
        return {
            'agent_config': local_vars.get('AGENT_2_CONFIG'),
            'conversation_config': local_vars.get('CONVERSATION_CONFIG'),
            'config_file': os.path.basename(config_file_path)
        }
    except Exception as e:
        print(f"Error loading config from {config_file_path}: {e}")
        return None

def run_single_conversation(client, agent1_config, agent2_config, conversation_config, config_name, conversation_id):
    """Run a single conversation between two agents."""
    # Initialize agents
    agent1 = ChatGPTAgent(
        name=agent1_config["name"],
        system_prompt=agent1_config["system_prompt"],
        client=client,
        model=agent1_config["model"],
        temperature=agent1_config["temperature"],
        max_tokens=agent1_config["max_tokens"]
    )
    
    agent2 = ChatGPTAgent(
        name=agent2_config["name"],
        system_prompt=agent2_config["system_prompt"],
        client=client,
        model=agent2_config["model"],
        temperature=agent2_config["temperature"],
        max_tokens=agent2_config["max_tokens"]
    )
    
    # Create output filename using conversation ID
    output_filename = f"conversation_log_{conversation_id}.txt"
    recorder = ConversationRecorder(output_filename)
    
    print(f"\n🤖 Starting conversation with {config_name}")
    print(f"Agent 1: {agent1.name}")
    print(f"Agent 2: {agent2.name}")
    print(f"Max turns: {conversation_config['max_turns']}")
    print(f"💾 Output file: {output_filename}")
    print("=" * 80)
    
    # Start the conversation
    current_message = conversation_config["initial_message"]
    current_speaker = agent1
    next_speaker = agent2
    
    # Log the initial message
    recorder.log_message(current_speaker.name, current_message)
    
    # Main conversation loop
    for turn in range(conversation_config["max_turns"]):
        try:
            # Get response from the next speaker
            response = next_speaker.get_response(current_message)
            
            # Validate response is not empty or just an error message
            if not response or response.startswith("[Error:"):
                print(f"⚠️  Invalid response from {next_speaker.name}, stopping conversation.")
                break
            
            # Log the response
            recorder.log_message(next_speaker.name, response)
            
            # Prepare for next turn
            current_message = response
            current_speaker, next_speaker = next_speaker, current_speaker
            
            # Add a small pause between responses
            import time
            time.sleep(1)
            
        except KeyboardInterrupt:
            print("\nConversation interrupted by user.")
            break
        except Exception as e:
            print(f"Error during conversation turn {turn + 1}: {e}")
            break
    
    # Save the conversation
    if conversation_config["save_to_file"]:
        recorder.save_conversation()
    
    return True

def main():
    """Main function to run conversations with all client configurations"""
    # Load environment variables
    load_dotenv()
    
    # Set up OpenAI client
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in environment variables.")
        print("Please set your OpenAI API key in the .env file.")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Find all client configuration files
    summary_dir = "/Users/d.g/Desktop/Research/Counseling LLM/Counseling_LLM_Agents/summary"
    config_pattern = os.path.join(summary_dir, "client_config_*.py")
    config_files = glob.glob(config_pattern)
    
    if not config_files:
        print(f"❌ No client configuration files found in {summary_dir}")
        print("Please run the transcript processing script first to generate client configs.")
        return
    
    config_files.sort()  # Process in order
    print(f"🚀 Found {len(config_files)} client configurations to process")
    print(f"📁 Output will be saved to the 'output' folder")
    
    # Confirm before processing
    response = input(f"\n⚠️  This will run {len(config_files)} conversations and make many API calls. Continue? (y/N): ")
    if response.lower() != 'y':
        print("❌ Cancelled by user.")
        return
    
    successful_count = 0
    failed_count = 0
    
    # Process each client configuration
    for i, config_file in enumerate(config_files):
        print(f"\n📋 Processing {i+1}/{len(config_files)}: {os.path.basename(config_file)}")
        
        # Extract conversation ID from filename (e.g., "client_config_300.py" -> "300")
        filename = os.path.basename(config_file)
        conversation_id = filename.replace('client_config_', '').replace('.py', '')
        
        # Load client configuration
        client_config = load_client_config(config_file)
        
        if not client_config or not client_config['agent_config'] or not client_config['conversation_config']:
            print(f"  ❌ Failed to load configuration from {os.path.basename(config_file)}")
            failed_count += 1
            continue
        
        try:
            # Run conversation with this client config
            success = run_single_conversation(
                client, 
                AGENT_1_CONFIG,  # Fixed counselor config
                client_config['agent_config'], 
                client_config['conversation_config'],
                client_config['config_file'],
                conversation_id  # Pass the extracted conversation ID
            )
            
            if success:
                print(f"  ✅ Conversation completed successfully")
                successful_count += 1
            else:
                print(f"  ❌ Conversation failed")
                failed_count += 1
                
        except Exception as e:
            print(f"  ❌ Error running conversation: {e}")
            failed_count += 1
        
        # Add delay between conversations to avoid rate limits
        if i < len(config_files) - 1:  # Don't delay after the last one
            import time
            time.sleep(2)
    
    # Final summary
    print(f"\n📊 Batch processing complete:")
    print(f"  ✅ Successful conversations: {successful_count}")
    print(f"  ❌ Failed conversations: {failed_count}")
    print(f"  📁 Check the 'output' folder for conversation logs")
    print("\n🎉 All conversations completed!")

if __name__ == "__main__":
    main()
