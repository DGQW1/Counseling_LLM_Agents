"""
Test script to verify the batch conversation processing functionality
with a single client configuration before running all conversations.
"""

import os
from chatgpt_conversation import load_client_config, run_single_conversation, AGENT_1_CONFIG
from dotenv import load_dotenv
from openai import OpenAI

def test_single_conversation():
    """Test the conversation system with a single client configuration."""
    print("🧪 Testing batch conversation system with a single client config...")
    
    # Load environment variables
    load_dotenv()
    
    # Check for API key
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("❌ Error: OPENAI_API_KEY not found in environment variables.")
        print("Please set your OpenAI API key in the .env file.")
        return
    
    client = OpenAI(api_key=api_key)
    
    # Find a test configuration file
    summary_dir = "/Users/d.g/Desktop/Research/Counseling LLM/Counseling_LLM_Agents/summary"
    test_files = [f for f in os.listdir(summary_dir) if f.startswith('client_config_') and f.endswith('.py')]
    
    if not test_files:
        print("❌ No client configuration files found for testing.")
        print("Please run the transcript processing script first to generate client configs.")
        return
    
    # Use the first available config file
    test_file = os.path.join(summary_dir, sorted(test_files)[0])
    
    # Extract conversation ID from filename
    filename = os.path.basename(test_file)
    conversation_id = filename.replace('client_config_', '').replace('.py', '')
    
    print(f"📄 Testing with: {os.path.basename(test_file)}")
    print(f"🆔 Conversation ID: {conversation_id}")
    
    # Load the client configuration
    client_config = load_client_config(test_file)
    
    if not client_config or not client_config['agent_config']:
        print(f"❌ Failed to load configuration from {os.path.basename(test_file)}")
        return
    
    print(f"👤 Client Profile: {client_config['agent_config']['system_prompt'][:100]}...")
    print(f"📝 Output File: {client_config['conversation_config']['output_filename']}")
    
    # Confirm before running
    response = input(f"\n🤖 Run test conversation? (y/N): ")
    if response.lower() != 'y':
        print("❌ Test cancelled.")
        return
    
    try:
        # Run the conversation
        success = run_single_conversation(
            client,
            AGENT_1_CONFIG,  # Fixed counselor config
            client_config['agent_config'],
            client_config['conversation_config'],
            client_config['config_file'],
            conversation_id  # Pass the extracted conversation ID
        )
        
        if success:
            print(f"\n✅ Test successful!")
            print(f"📁 Check the 'output' folder for the conversation log.")
        else:
            print(f"\n❌ Test failed.")
            
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")

if __name__ == "__main__":
    test_single_conversation()
