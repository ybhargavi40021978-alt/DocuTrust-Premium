"""
Quick setup script for Groq integration
"""
import os

# Update .env file
env_path = '.env'
with open(env_path, 'r') as f:
    content = f.read()

# Update with Groq settings
content = content.replace(
    'OPENAI_API_KEY=sk-your-actual-openai-api-key-here',
    'OPENAI_API_KEY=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'
)
content = content.replace(
    'OPENAI_MODEL=gpt-3.5-turbo',
    'OPENAI_MODEL=llama-3.3-70b-versatile'
)

# Add base URL if not present
if 'OPENAI_BASE_URL' not in content:
    content += '\nOPENAI_BASE_URL=https://api.groq.com/openai/v1\n'

with open(env_path, 'w') as f:
    f.write(content)

print("✅ .env file updated for Groq!")
print("🚀 Now run: pip install groq && python -m app.main")