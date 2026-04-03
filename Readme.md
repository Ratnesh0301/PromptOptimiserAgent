# 🚀 AI Prompt Optimization Agent

## Overview
The **AI Prompt Optimization Agent** is an end-to-end intelligent system designed to take basic user prompts and progressively elevate them into highly detailed, effective, and structured prompts. It utilizes a state-of-the-art multi-step agentic workflow powered by **LangGraph** and the **Groq API**, wrapped in an interactive **Streamlit** user interface.

As seen in the application, simply inputting a basic idea (e.g., *"Create an END to END Agentic AI Project for the IT Compliance Checker"*) triggers the agent to critically analyze the prompt. It addresses ambiguities, injects missing constraints (like version compatibility or legacy system integration), incorporates evaluation criteria (like cost/resource limits), and handles edge cases, resulting in a significantly upgraded and production-ready system prompt.

## ✨ Features
- **Interactive UI**: Clean, responsive frontend built with Streamlit.
- **Agentic Workflow**: Uses LangGraph to route the input through a multi-stage refinement pipeline.
- **Deep Critical Analysis**: Employs rigorous reasoning logic to evaluate constraints, edge cases, dependencies, and real-world applicability.
- **Optimized Prompt Generation**: Outputs rigorous and comprehensive prompts ready for complex LLM execution.
- **High-Speed Execution**: Powered by Groq's high-speed inference endpoints.

## 🧠 How It Works (LangGraph Pipeline)

The core logic executes through a state machine featuring 4 specialized nodes:
1. **Classify**: Analyzes the input prompt to categorize its intention and domain.
2. **Optimize**: The initial expansion and refinement of the raw prompt based on its classification.
3. **Critic**: A stringent evaluation stage that critiques the 'optimized' prompt. It acts as a prompt critic, identifying ambiguities, finding missing constraints, questioning real-world applicability, and planning for necessary edge-cases (like handling incomplete data or system outages).
4. **Generate**: Produces the final refined prompt and output based on the critic's deep review.

## 🛠 Tech Stack
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Orchestration**: [LangGraph](https://langchain-ai.github.io/langgraph/) & LangChain
- **LLM/Inference**: [Groq](https://groq.com/) API (Current Model: `qwen/qwen3-32b`)
- **Language**: Python 3.10+

## ⚙️ Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd PromptOptimiserAgent
   ```

2. **Install dependencies:**
   Ensure you have a virtual environment set up, then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Environment Setup:**
   Create a `.env` file in the root directory and add your Groq API key:
   ```ini
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the Application:**
   ```bash
   streamlit run app.py
   ```

## 📂 Project Structure

```text
PromptOptimiserAgent/
├── app.py                 # Streamlit frontend entry point
├── main.py                
├── agents/                
│   ├── graph.py           # LangGraph state machine flow (edges/nodes)
│   └── nodes.py           # Logic/Invokers for classify, optimize, critic, and generate
├── config/                # Configuration settings
├── prompts/               # Prompt templates for independent agent nodes
│   ├── classifier_prompt.py
│   ├── optimizer_prompt.py
│   ├── critic_prompt.py
│   └── generator_prompt.py
├── utils/                 
│   └── llm.py             # LLM instantiation logic using ChatGroq
├── requirements.txt       # Project python dependencies
├── .env                   # Environment variables
└── Readme.md              # Project documentation
```
