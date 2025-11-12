"""
Human-in-the-Loop Example

This example demonstrates a key HumAInity principle:
AI should assist and recommend, but humans should make final decisions.

In this example, Claude helps a doctor by analyzing symptoms and suggesting
possible diagnoses, but the doctor must review and approve everything.
"""

import sys
sys.path.append('..')

from src.claude_client import ClaudeClient


def medical_assistant_demo():
    """
    Demonstrate a medical decision support system where Claude assists
    but the human doctor makes all final decisions.
    
    This embodies the HumAInity principles:
    - Thoughtfully Crafted: Clear structure and error handling
    - Trustworthy: Transparent about confidence levels
    - Human-Centered: Doctor always in control
    """
    
    client = ClaudeClient(max_tokens=2048)
    
    # System prompt emphasizes the assistant role
    system_prompt = """You are a medical decision support assistant. Your role is to:

1. Analyze patient symptoms carefully
2. Suggest possible diagnoses with confidence levels
3. ALWAYS emphasize that a human doctor must make the final decision
4. Explain your reasoning clearly
5. Highlight when you're uncertain
6. Flag any critical symptoms that need immediate attention

Remember: You assist doctors, you don't replace them. Every recommendation 
must be reviewed and approved by a qualified medical professional."""

    # Simulated patient case
    patient_symptoms = """
    Patient: 45-year-old male
    Symptoms: 
    - Persistent cough for 3 weeks
    - Occasional chest pain when breathing deeply
    - Low-grade fever (99-100°F)
    - Fatigue
    - Recent international travel
    
    Medical history: Generally healthy, no chronic conditions
    """
    
    print("=" * 80)
    print("MEDICAL DECISION SUPPORT SYSTEM DEMO")
    print("Human-in-the-Loop Pattern")
    print("=" * 80)
    print("\n📋 Patient Information:")
    print(patient_symptoms)
    
    # Step 1: Get AI analysis
    print("\n🤖 Asking Claude for initial analysis...\n")
    
    result = client.chat(
        user_message=f"""Please analyze these patient symptoms and provide:
1. Top 3-5 possible diagnoses with confidence levels
2. Your reasoning for each
3. Recommended next steps
4. Any red flags that need immediate attention

Patient information:
{patient_symptoms}

Remember to be clear about uncertainty and emphasize that a doctor must review.""",
        system_prompt=system_prompt
    )
    
    if "error" in result:
        print(f"❌ Error: {result['error']}")
        return
    
    print("=" * 80)
    print("AI ASSISTANT'S ANALYSIS:")
    print("=" * 80)
    print(result['response'])
    print("\n" + "=" * 80)
    
    # Step 2: Human review (simulated)
    print("\n👨‍⚕️ DOCTOR'S REVIEW (Human-in-the-Loop):")
    print("-" * 80)
    print("The doctor now reviews Claude's suggestions and makes decisions:")
    print()
    print("✓ Reviews all suggested diagnoses")
    print("✓ Considers patient's full medical context")  
    print("✓ Orders appropriate tests based on clinical judgment")
    print("✓ Makes final diagnosis after test results")
    print()
    print("The AI provides helpful analysis, but the doctor remains")
    print("in control of all medical decisions and patient care.")
    print("-" * 80)
    
    # Step 3: Ask for clarification (shows interactive loop)
    print("\n💬 Doctor asks for clarification...\n")
    
    followup_result = client.chat(
        user_message="What specific tests would you recommend to differentiate between these diagnoses? Please explain the reasoning.",
        system_prompt=system_prompt,
        conversation_history=[
            {"role": "user", "content": f"Analyze these symptoms: {patient_symptoms}"},
            {"role": "assistant", "content": result['response']}
        ]
    )
    
    if "error" not in followup_result:
        print("=" * 80)
        print("AI ASSISTANT'S TEST RECOMMENDATIONS:")
        print("=" * 80)
        print(followup_result['response'])
        print("\n" + "=" * 80)
    
    # Summary
    print("\n✅ KEY HUMANITY PRINCIPLES DEMONSTRATED:")
    print()
    print("1. 🎯 Thoughtfully Crafted:")
    print("   - Clear system prompt defining AI's role")
    print("   - Structured analysis with confidence levels")
    print("   - Proper error handling")
    print()
    print("2. 🔒 Trustworthy:")
    print("   - AI explains its reasoning transparently")
    print("   - Acknowledges uncertainty and limitations")
    print("   - Cites confidence levels for recommendations")
    print()
    print("3. 👥 Human-Centered:")
    print("   - Doctor always in control of decisions")
    print("   - AI assists but doesn't prescribe")
    print("   - Clear handoff points for human judgment")
    print("   - Interactive clarification loop")
    print()
    
    # Token usage
    total_tokens = (
        result['usage']['input_tokens'] + 
        result['usage']['output_tokens'] +
        followup_result['usage']['input_tokens'] +
        followup_result['usage']['output_tokens']
    )
    print(f"📊 Total tokens used: {total_tokens}")
    print()


def main():
    """Run the human-in-the-loop demo."""
    try:
        medical_assistant_demo()
    except Exception as e:
        print(f"\n❌ Error running demo: {e}")
        print("\nMake sure you have:")
        print("1. Set your ANTHROPIC_API_KEY in .env file")
        print("2. Installed requirements: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
