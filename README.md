# 🐍 Python + Claude API Starter Template

A beginner-friendly starter template for building AI applications with Claude using Python. Perfect for the HumAInity Hackathon!

## 🎯 What This Template Includes

- Simple Python project structure
- Claude API integration examples
- Environment variable setup
- Basic error handling
- Example human-in-the-loop patterns
- Helpful comments and documentation

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- An Anthropic API key ([get one here](https://console.anthropic.com/))

### Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd python-claude-starter
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your API key:
```bash
# Create a .env file
echo "ANTHROPIC_API_KEY=your_api_key_here" > .env
```

4. Run the example:
```bash
python examples/basic_chat.py
```

## 📁 Project Structure

```
python-claude-starter/
├── README.md                 # You are here!
├── requirements.txt          # Python dependencies
├── .env.example             # Example environment variables
├── .gitignore               # Git ignore file
├── src/
│   ├── __init__.py
│   ├── claude_client.py     # Claude API wrapper
│   └── utils.py             # Helper functions
├── examples/
│   ├── basic_chat.py        # Simple conversation example
│   ├── human_in_loop.py     # Human-in-the-loop pattern
│   └── structured_output.py # Getting structured responses
└── tests/
    └── test_claude_client.py # Basic tests
```

## 💡 Example Use Cases for HumAInity

### 1. Human-in-the-Loop Decision Making
See `examples/human_in_loop.py` for a pattern where Claude provides recommendations but humans make final decisions.

### 2. Transparent AI Reasoning
Examples show how to ask Claude to explain its reasoning, making the AI's decision-making process visible.

### 3. Graceful Error Handling
All examples include proper error handling so your app fails gracefully and informs users clearly.

## 🎓 Learning Resources

- [Claude API Documentation](https://docs.anthropic.com/)
- [Prompt Engineering Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
- [Python Best Practices](https://docs.python-guide.org/)

## 🤝 HumAInity Principles in This Template

### Thoughtfully Crafted
- Clear code structure and organization
- Helpful comments explaining key concepts
- Proper error handling
- Well-documented functions

### Trustworthy
- Transparent about API calls and costs
- Clear error messages
- Logs important decisions
- Validates inputs and outputs

### Human-Centered
- Examples emphasize human oversight
- Clear prompts that explain what Claude is doing
- User confirmation for important actions
- Accessible to beginners

## 🛠️ Customization Tips

1. **Add Your Own Prompts**: Modify the system prompts in the examples to fit your use case
2. **Extend the Client**: Add methods to `claude_client.py` for your specific needs
3. **Add More Examples**: Create new files in `examples/` for different patterns
4. **Improve Error Handling**: Add domain-specific error handling for your application

## 📊 Cost Tracking

This template includes basic token counting to help you track API usage costs. See the Claude API documentation for current pricing.

## 🐛 Common Issues

### "API key not found"
Make sure you've created a `.env` file with your API key.

### "Module not found"
Run `pip install -r requirements.txt` to install all dependencies.

### Rate limits
The free tier has rate limits. Add delays between requests if needed.

## 🎉 Ready to Build?

This template gives you everything you need to start building your HumAInity hackathon project. Focus on your unique idea and let this handle the boilerplate!

Good luck! 🚀

## 📝 License

MIT License - feel free to use this for your hackathon project and beyond!
