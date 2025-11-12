"""
Claude API Client Wrapper

This module provides a simple, beginner-friendly interface to the Claude API.
It handles common tasks like authentication, error handling, and response parsing.
"""

import os
from typing import List, Dict, Optional
from anthropic import Anthropic
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class ClaudeClient:
    """
    A simple wrapper around the Anthropic Claude API.
    
    This class makes it easy to interact with Claude by handling:
    - API authentication
    - Message formatting
    - Error handling
    - Token counting
    """
    
    def __init__(
        self, 
        api_key: Optional[str] = None,
        model: str = "claude-sonnet-4-20250514",
        max_tokens: int = 1024
    ):
        """
        Initialize the Claude client.
        
        Args:
            api_key: Your Anthropic API key (or set ANTHROPIC_API_KEY env var)
            model: Which Claude model to use
            max_tokens: Maximum tokens in the response
        """
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key not found! Set ANTHROPIC_API_KEY environment variable "
                "or pass api_key parameter."
            )
        
        self.model = model
        self.max_tokens = max_tokens
        self.client = Anthropic(api_key=self.api_key)
        
    def chat(
        self, 
        user_message: str,
        system_prompt: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict:
        """
        Send a message to Claude and get a response.
        
        Args:
            user_message: The message from the user
            system_prompt: Optional system prompt to guide Claude's behavior
            conversation_history: Optional list of previous messages
            
        Returns:
            A dictionary containing:
                - response: Claude's text response
                - usage: Token usage information
                - model: Model used
                
        Example:
            >>> client = ClaudeClient()
            >>> result = client.chat("Hello, Claude!")
            >>> print(result['response'])
        """
        try:
            # Build the message history
            messages = conversation_history or []
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            # Make the API call
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system_prompt if system_prompt else None,
                messages=messages
            )
            
            # Extract the text response
            response_text = response.content[0].text
            
            return {
                "response": response_text,
                "usage": {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens,
                },
                "model": response.model,
                "stop_reason": response.stop_reason
            }
            
        except Exception as e:
            # Provide helpful error messages
            return {
                "response": None,
                "error": str(e),
                "error_type": type(e).__name__
            }
    
    def chat_streaming(
        self,
        user_message: str,
        system_prompt: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ):
        """
        Send a message to Claude and stream the response word by word.
        
        This is useful for creating a more interactive experience where
        users see Claude "typing" in real-time.
        
        Args:
            user_message: The message from the user
            system_prompt: Optional system prompt
            conversation_history: Optional list of previous messages
            
        Yields:
            Chunks of text as they arrive from Claude
            
        Example:
            >>> client = ClaudeClient()
            >>> for chunk in client.chat_streaming("Tell me a story"):
            >>>     print(chunk, end="", flush=True)
        """
        try:
            messages = conversation_history or []
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            with self.client.messages.stream(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system_prompt if system_prompt else None,
                messages=messages
            ) as stream:
                for text in stream.text_stream:
                    yield text
                    
        except Exception as e:
            yield f"\n\nError: {str(e)}"


def estimate_tokens(text: str) -> int:
    """
    Rough estimate of token count.
    
    Claude uses a tokenizer that splits text into tokens (word pieces).
    This is a rough approximation: 1 token ≈ 4 characters for English.
    
    For exact counts, use the API response's usage information.
    
    Args:
        text: The text to estimate tokens for
        
    Returns:
        Estimated number of tokens
    """
    return len(text) // 4


def format_conversation_history(messages: List[Dict[str, str]]) -> str:
    """
    Format conversation history for display.
    
    Args:
        messages: List of message dictionaries with 'role' and 'content'
        
    Returns:
        Formatted string representation
    """
    formatted = []
    for msg in messages:
        role = msg['role'].upper()
        content = msg['content']
        formatted.append(f"{role}: {content}")
    return "\n\n".join(formatted)
