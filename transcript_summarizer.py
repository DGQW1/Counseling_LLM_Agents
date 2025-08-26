"""
Script to process transcript files and generate client agent configurations using ChatGPT summarization.
"""

import os
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv
import time
import json

# Load environment variables
load_dotenv()

class TranscriptSummarizer:
    def __init__(self):
        """Initialize the transcript summarizer with OpenAI client."""
        self.client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.transcripts_dir = "/Users/d.g/Desktop/Research/Counseling LLM/Counseling_LLM_Agents/transcripts"
        self.summary_dir = "/Users/d.g/Desktop/Research/Counseling LLM/Counseling_LLM_Agents/summary"
        
        # Ensure summary directory exists
        os.makedirs(self.summary_dir, exist_ok=True)
    
    def read_transcript(self, file_path):
        """Read and process a transcript CSV file."""
        try:
            df = pd.read_csv(file_path, sep='\t')
            
            # Filter to only participant responses (excluding Ellie/system)
            participant_responses = df[df['speaker'] == 'Participant']['value'].tolist()
            
            # Combine all participant responses into a single text
            full_transcript = "\n".join(participant_responses)
            
            return full_transcript
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return None
    
    def generate_client_summary(self, transcript_text):
        """Generate client situation summary using ChatGPT."""
        prompt = f"""
        Analyze the following counseling session transcript from the client's perspective. Based on the client's responses, create a concise system prompt that describes:
        1. What kind of support they're seeking
        2. Their situation
        3. Their main concerns or issues
        4. Their communication style and personality
        5. Any specific therapy goals or areas of focus
        
        Format your response as a system prompt that would be used to configure an AI agent to roleplay as this client in future counseling sessions.
        
        Example format: "You are someone seeking counseling support. You have been feeling stressed about work-life balance and are looking for guidance. You are open to sharing your thoughts and feelings, but sometimes hesitant. Respond naturally as someone would in a counseling session. Give complete, thoughtful responses and maintain the flow of conversation. End the conversation when you sense the client is ready to end the session."
        
        Transcript (Client responses only):
        {transcript_text}
        
        System prompt:
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are an expert in psychology and counseling who specializes in understanding client needs and creating accurate psychological profiles."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=300,
                temperature=0.3
            )
            
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error generating summary: {e}")
            return None
    
    def create_config_file(self, transcript_id, summary):
        """Create a configuration file with the client summary."""
        config_content = f'''# Agent 2 Configuration (Client) - Generated from transcript {transcript_id}
AGENT_2_CONFIG = {{
    "name": "Client", 
    "system_prompt": """{summary}""",
    "model": "gpt-4o", 
    "temperature": 0.8,
    "max_tokens": 400
}}

# Conversation Settings
CONVERSATION_CONFIG = {{
    "max_turns": 15,  # Maximum number of conversation turns
    "initial_message": "Hi, I'm glad you could make it today.",
    "save_to_file": True,
    "output_filename": "conversation_log_{transcript_id}.txt"
}}
'''
        
        output_file = os.path.join(self.summary_dir, f"client_config_{transcript_id}.py")
        
        try:
            with open(output_file, 'w') as f:
                f.write(config_content)
            return output_file
        except Exception as e:
            print(f"Error writing config file: {e}")
            return None
    
    def process_all_transcripts(self):
        """Process all transcript files in the transcripts directory."""
        transcript_files = [f for f in os.listdir(self.transcripts_dir) if f.endswith('_TRANSCRIPT.csv')]
        transcript_files.sort()  # Process in order
        
        processed_count = 0
        failed_count = 0
        
        print(f"Found {len(transcript_files)} transcript files to process.")
        
        for i, filename in enumerate(transcript_files):
            # Extract transcript ID from filename (e.g., "300_TRANSCRIPT.csv" -> "300")
            transcript_id = filename.split('_')[0]
            
            print(f"Processing {i+1}/{len(transcript_files)}: {filename}")
            
            # Read transcript
            file_path = os.path.join(self.transcripts_dir, filename)
            transcript_text = self.read_transcript(file_path)
            
            if transcript_text is None or len(transcript_text.strip()) == 0:
                print(f"  ❌ Skipping {filename} - no participant data found")
                failed_count += 1
                continue
            
            # Generate summary
            summary = self.generate_client_summary(transcript_text)
            
            if summary is None:
                print(f"  ❌ Failed to generate summary for {filename}")
                failed_count += 1
                continue
            
            # Create config file
            config_file = self.create_config_file(transcript_id, summary)
            
            if config_file:
                print(f"  ✅ Created: {os.path.basename(config_file)}")
                processed_count += 1
            else:
                print(f"  ❌ Failed to create config file for {filename}")
                failed_count += 1
            
            # Add a small delay to avoid hitting API rate limits
            time.sleep(1)
        
        print(f"\n📊 Processing complete:")
        print(f"  ✅ Successfully processed: {processed_count}")
        print(f"  ❌ Failed: {failed_count}")
        print(f"  📁 Output directory: {self.summary_dir}")

def main():
    """Main function to run the transcript summarizer."""
    print("🚀 Starting transcript summarization process...")
    print("This will process all CSV files in the transcripts folder and generate client configurations.")
    
    # Check for OpenAI API key
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY environment variable not found.")
        print("Please set your OpenAI API key in a .env file or environment variable.")
        print("You can create a .env file with the following content:")
        print("OPENAI_API_KEY=your_api_key_here")
        return
    
    # Confirm before processing
    response = input("\n⚠️  This will make many API calls to OpenAI and may incur costs. Continue? (y/N): ")
    if response.lower() != 'y':
        print("❌ Cancelled by user.")
        return
    
    summarizer = TranscriptSummarizer()
    summarizer.process_all_transcripts()
    
    print("\n🎉 Processing complete!")
    print("Check the 'summary' folder for generated client configuration files.")

if __name__ == "__main__":
    main()
