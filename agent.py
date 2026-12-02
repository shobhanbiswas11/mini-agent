# mini-agent, step 0: one call to the model. No tools, no loop. It can only talk.
#   python agent.py "In one sentence: what is a coding agent?"
import os
import sys

import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
MODEL = os.environ.get("MODEL", "claude-opus-5-5")

response = client.messages.create(
    model=MODEL,
    max_tokens=2000,
    messages=[{"role": "user", "content": " ".join(sys.argv[1:]) or "In one sentence: what is a coding agent?"}],
)
for block in response.content:
    if block.type == "text":
        print(block.text)
