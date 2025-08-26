# Counseling LLM Agents

This project provides tools for creating AI-powered counseling conversations using ChatGPT agents. It includes both manual agent configuration and automated transcript processing to generate realistic client profiles from real counseling session data.

## Features

### Core Conversation System
- 🤖 Two independent ChatGPT agents with customizable personalities
- 💬 Automatic conversation flow between agents
- 📝 Real-time conversation logging and file saving
- ⚙️ Configurable conversation parameters
- 🎭 Pre-configured counselor/client scenario (customizable)

### Automated Transcript Processing
- 📊 Process real counseling session transcripts (CSV format)
- 🧠 AI-powered client profile generation using ChatGPT
- 🔄 Automated agent configuration file creation
- 📁 Batch processing of multiple transcript files
- 🎯 Client-specific conversation log files

## Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up OpenAI API Key**
   - Create an account at [OpenAI](https://platform.openai.com/)
   - Get your API key from the API section
   - Add your API key to the `.env` file:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   ```

3. **Customize Agent Personalities** (Optional)
   - Edit `config.py` to modify agent prompts, models, and settings
   - Change the conversation scenario to fit your needs

## Usage

### Running Conversations

#### Batch Process All Client Configurations
Run conversations with all generated client profiles:
```bash
python chatgpt_conversation.py
```

This will:
- Find all client configuration files in the `summary/` folder
- Run a conversation between the counselor and each client profile
- Save each conversation to the `output/` folder with unique filenames
- Display progress and final statistics

#### Test Single Conversation
To test the conversation system with one client configuration:
```bash
python test_conversation_batch.py
```

### Processing Transcripts

#### Test with Single Transcript
To test the functionality with just one transcript:
```bash
python test_single_transcript.py
```

#### Process All Transcripts
To process all transcripts in the `transcripts/` folder:
```bash
python transcript_summarizer.py
```

This will:
- Read all CSV transcript files from the `transcripts/` folder
- Extract participant responses (excluding system/Ellie messages)
- Generate client summaries using ChatGPT
- Create configuration files in the `summary/` folder
- Generate unique output filenames for each client (e.g., `conversation_log_300.txt`)

## Configuration

### Agent Settings (`config.py`)

- **system_prompt**: The personality and behavior instructions for each agent
- **model**: OpenAI model to use (e.g., "gpt-3.5-turbo", "gpt-4")
- **temperature**: Creativity level (0.0 = deterministic, 1.0 = very creative)
- **max_tokens**: Maximum response length

### Conversation Settings

- **max_turns**: Number of conversation exchanges
- **initial_message**: How the conversation starts
- **output_filename**: Name of the saved conversation file

## Example Output

```
🤖 ChatGPT Conversation Started!
Agent 1: Counselor
Agent 2: Client
Max turns: 20
================================================================================
[14:30:15] Counselor: Hi, I'm glad you could make it today. How are you feeling right now?
--------------------------------------------------------------------------------
[14:30:18] Client: Thank you for seeing me. I've been feeling quite overwhelmed lately...
--------------------------------------------------------------------------------
```

## Customization Ideas

- **Debate scenario**: Two agents with opposing viewpoints
- **Interview setup**: Interviewer and interviewee
- **Creative writing**: Collaborative storytelling
- **Educational**: Teacher and student dialogue
- **Business**: Negotiation or planning scenarios

## Generated Transcript Configurations

The transcript processing will create configuration files in the `summary/` folder with names like:
- `client_config_300.py`
- `client_config_301.py` 
- etc.

Each file contains:
- `AGENT_2_CONFIG` - Client agent configuration with generated system prompt
- `CONVERSATION_CONFIG` - Standard conversation settings with unique output filename

### Example Generated Config

```python
# Agent 2 Configuration (Client) - Generated from transcript 300
AGENT_2_CONFIG = {
    "name": "Client", 
    "system_prompt": """You are someone seeking counseling support. You have been feeling stressed about work-life balance and are looking for guidance. You are open to sharing your thoughts and feelings, but sometimes hesitant. Respond naturally as someone would in a counseling session.""",
    "model": "gpt-4o", 
    "temperature": 0.8,
    "max_tokens": 200
}

# Conversation Settings  
CONVERSATION_CONFIG = {
    "max_turns": 20,
    "initial_message": "Hi, I'm glad you could make it today.",
    "save_to_file": True,
    "output_filename": "conversation_log_300.txt"
}
```

## Project Files

### Core Scripts
- `chatgpt_conversation.py`: Main conversation script (batch processes all client configs)
- `config.py`: Agent and conversation configuration (now only used for reference)
- `transcript_summarizer.py`: Main transcript processing script
- `test_single_transcript.py`: Test script for single transcript processing
- `test_conversation_batch.py`: Test script for single conversation processing

### Data & Configuration
- `transcripts/`: Folder containing CSV transcript files (~189 files)
- `summary/`: Generated client configuration files
- `requirements.txt`: Python dependencies
- `.env`: Environment variables (API keys)

### Generated Output
- `output/`: Folder containing all generated conversation logs
- `output/conversation_log_[ID].txt`: Client-specific conversation logs (e.g., `conversation_log_300.txt`, `conversation_log_301.txt`)

## Troubleshooting

### General Issues
- **API Key Error**: Make sure your OpenAI API key is correctly set in `.env`
- **Rate Limits**: If you hit rate limits, add delays between API calls
- **Long Responses**: Adjust `max_tokens` in config to control response length
- **Conversation Flow**: Modify system prompts to improve agent interactions

### Transcript Processing Issues
- **CSV Format Errors**: Ensure transcript files are tab-separated with columns: `start_time`, `stop_time`, `speaker`, `value`
- **No Participant Data**: Some transcripts may not contain participant responses (only Ellie/system messages)
- **API Costs**: Processing all ~189 transcripts will make many API calls - use the test script first
- **Failed Processing**: Check the console output for specific error messages and file names

## Notes

- Processing all transcripts will make many API calls and incur OpenAI costs
- The script includes rate limiting (1 second delay between requests)
- Failed transcripts are logged and counted in the final report
- Only participant responses are used for summarization (Ellie responses are filtered out)
- Each generated client profile creates a unique conversation log file for easy tracking

