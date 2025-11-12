"""
Basic Chat Example

This example shows the simplest way to interact with Claude:
send a message and get a response.
"""

import sys
sys.path.append('..')

from src.claude_client import ClaudeClient


def main():
    """Run a simple chat example."""
    
    # Initialize the Claude client
    # This will use your ANTHROPIC_API_KEY from the .env file
    print("Initializing Claude client...")
    client = ClaudeClient()
    
    # Send a simple message
    print("\nSending message to Claude...\n")
    
    result = client.chat(
        user_message="Hello! Can you explain what makes a good human-in-the-loop AI system?",
        system_prompt="You are a helpful AI assistant explaining AI concepts clearly."
    )
    
    # Check if there was an error
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    # Print Claude's response
    print("=" * 80)
    print("CLAUDE'S RESPONSE:")
    print("=" * 80)
    print(result['response'])
    print("\n" + "=" * 80)
    
    # Print usage information
    print("\n📊 Token Usage:")
    print(f"   Input tokens:  {result['usage']['input_tokens']}")
    print(f"   Output tokens: {result['usage']['output_tokens']}")
    print(f"   Total tokens:  {result['usage']['input_tokens'] + result['usage']['output_tokens']}")
    print(f"   Model used:    {result['model']}")
    
    print("\n✅ Example completed successfully!")


if __name__ == "__main__":
    main()
