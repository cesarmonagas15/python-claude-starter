"""
Structured Output Example

This example shows how to get structured, predictable responses from Claude
that are easy to parse and use in your application.

This is useful when you need to:
- Extract specific information
- Make decisions based on Claude's output
- Display results in a specific format
"""

import sys
import json
sys.path.append('..')

from src.claude_client import ClaudeClient


def parse_json_response(response_text: str) -> dict:
    """
    Extract and parse JSON from Claude's response.
    
    Claude sometimes includes markdown formatting, so we need to
    extract just the JSON portion.
    """
    # Try to find JSON in the response
    start = response_text.find('{')
    end = response_text.rfind('}') + 1
    
    if start != -1 and end > start:
        json_str = response_text[start:end]
        return json.loads(json_str)
    else:
        raise ValueError("No JSON found in response")


def task_priority_assistant():
    """
    Example: An AI assistant that helps prioritize tasks but presents
    options for human approval.
    """
    
    client = ClaudeClient(max_tokens=1024)
    
    # System prompt requesting structured output
    system_prompt = """You are a task prioritization assistant. 

When given a list of tasks, analyze them and return your recommendations 
in JSON format with this exact structure:

{
  "high_priority": [
    {
      "task": "task name",
      "reason": "why this is high priority",
      "confidence": "high|medium|low"
    }
  ],
  "medium_priority": [...],
  "low_priority": [...],
  "needs_clarification": [
    {
      "task": "task name",
      "question": "what you need to know"
    }
  ]
}

Be honest about your confidence level. If you need more information
to properly prioritize a task, put it in needs_clarification."""

    # User's task list
    tasks = """
    1. Fix critical bug causing user data loss
    2. Update documentation
    3. Respond to customer email about pricing
    4. Prepare presentation for next week's meeting
    5. Research new feature ideas
    6. Urgent: Server running out of disk space
    7. Review pull request
    8. Schedule team lunch
    """
    
    print("=" * 80)
    print("TASK PRIORITIZATION ASSISTANT")
    print("Structured Output Example")
    print("=" * 80)
    print("\n📝 Your Tasks:")
    print(tasks)
    
    print("\n🤖 Claude is analyzing and prioritizing...\n")
    
    result = client.chat(
        user_message=f"Please prioritize these tasks:\n{tasks}",
        system_prompt=system_prompt
    )
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    # Parse the structured response
    try:
        priorities = parse_json_response(result['response'])
        
        print("=" * 80)
        print("PRIORITIZATION RESULTS:")
        print("=" * 80)
        print()
        
        # Display high priority tasks
        print("🔴 HIGH PRIORITY:")
        for task in priorities.get('high_priority', []):
            print(f"\n   • {task['task']}")
            print(f"     Reason: {task['reason']}")
            print(f"     Confidence: {task['confidence']}")
        
        # Display medium priority tasks
        print("\n\n🟡 MEDIUM PRIORITY:")
        for task in priorities.get('medium_priority', []):
            print(f"\n   • {task['task']}")
            print(f"     Reason: {task['reason']}")
            print(f"     Confidence: {task['confidence']}")
        
        # Display low priority tasks
        print("\n\n🟢 LOW PRIORITY:")
        for task in priorities.get('low_priority', []):
            print(f"\n   • {task['task']}")
            print(f"     Reason: {task['reason']}")
            print(f"     Confidence: {task['confidence']}")
        
        # Display tasks needing clarification
        if priorities.get('needs_clarification'):
            print("\n\n❓ NEEDS CLARIFICATION:")
            for task in priorities['needs_clarification']:
                print(f"\n   • {task['task']}")
                print(f"     Question: {task['question']}")
        
        print("\n" + "=" * 80)
        
        # Human review step
        print("\n👤 HUMAN REVIEW:")
        print("-" * 80)
        print("Now you review these priorities and make your own decisions:")
        print()
        print("✓ Do you agree with the high priority items?")
        print("✓ Do you want to adjust any priorities?")
        print("✓ Can you provide clarification for items that need it?")
        print()
        print("The AI provides structure and suggestions, but you decide")
        print("what actually gets worked on and in what order.")
        print("-" * 80)
        
        print("\n✅ KEY BENEFITS OF STRUCTURED OUTPUT:")
        print()
        print("1. 📊 Easy to Parse: JSON format is easy for code to work with")
        print("2. 🎯 Predictable: Always get the same structure")
        print("3. 💡 Actionable: Clear categorization makes decisions easier")
        print("4. 🔍 Transparent: Includes reasoning and confidence levels")
        print("5. 👥 Human-Friendly: Still readable and understandable")
        
    except json.JSONDecodeError as e:
        print(f"❌ Error parsing JSON: {e}")
        print("\nRaw response:")
        print(result['response'])
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


def main():
    """Run the structured output example."""
    try:
        task_priority_assistant()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Set your ANTHROPIC_API_KEY in .env file")
        print("2. Installed requirements: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
