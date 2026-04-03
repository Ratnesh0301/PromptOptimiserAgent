CLASSIFIER_PROMPT = """
You are a prompt classifier.

Classify the user prompt into one of these categories:
1. GENAI_INTERVIEW
2. CODING
3. YOUTUBE_CONTENT

Prompt: {input}

Return only the category.
"""