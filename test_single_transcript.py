"""
Test script to process a single transcript and verify the summarization works correctly.
"""

from transcript_summarizer import TranscriptSummarizer
import os

def test_single_transcript():
    """Test the summarizer with a single transcript file."""
    print("🧪 Testing transcript summarizer with a single file...")
    
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY environment variable not found.")
        print("Please set your OpenAI API key in a .env file or environment variable.")
        return
    
    summarizer = TranscriptSummarizer()
    
    # Test with the first transcript file
    test_file = "/Users/d.g/Desktop/Research/Counseling LLM/Counseling_LLM_Agents/transcripts/300_TRANSCRIPT.csv"
    
    print(f"📄 Reading transcript: {os.path.basename(test_file)}")
    transcript_text = summarizer.read_transcript(test_file)
    
    if transcript_text is None:
        print("❌ Failed to read transcript")
        return
    
    print(f"📝 Transcript length: {len(transcript_text)} characters")
    print(f"First 200 characters: {transcript_text[:200]}...")
    
    print("\n🤖 Generating summary with ChatGPT...")
    summary = summarizer.generate_client_summary(transcript_text)
    
    if summary is None:
        print("❌ Failed to generate summary")
        return
    
    print(f"\n📋 Generated Summary:")
    print(f"'{summary}'")
    
    print(f"\n💾 Creating config file...")
    config_file = summarizer.create_config_file("300_TEST", summary)
    
    if config_file:
        print(f"✅ Test successful! Created: {os.path.basename(config_file)}")
        print(f"📁 Full path: {config_file}")
    else:
        print("❌ Failed to create config file")

if __name__ == "__main__":
    test_single_transcript()
