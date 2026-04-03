CRITIC_PROMPT = """
You are a prompt critic.

Analyze the optimized prompt and improve it further.

Focus on:
- Missing constraints
- Ambiguity
- Real-world applicability

Prompt: {optimized_prompt}

Return improved prompt.
"""