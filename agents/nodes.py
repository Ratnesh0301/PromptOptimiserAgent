from utils.llm import get_llm
from langchain_core.prompts import PromptTemplate

from prompts.classifier_prompt import CLASSIFIER_PROMPT
from prompts.optimizer_prompt import OPTIMIZER_PROMPT
from prompts.critic_prompt import CRITIC_PROMPT
from prompts.generator_prompt import GENERATOR_PROMPT

llm = get_llm()

def classify_node(state):
    prompt = PromptTemplate.from_template(CLASSIFIER_PROMPT)
    chain = prompt | llm
    category = chain.invoke({"input": state["input"]}).content 
    return {"category": category}

def optimize_node(state):
    prompt = PromptTemplate.from_template(OPTIMIZER_PROMPT)
    chain = prompt | llm
    optimized_prompt = chain.invoke({"input": state["input"], "category": state["category"]}).content
    return {"optimized_prompt": optimized_prompt}

def critic_node(state):
    prompt = PromptTemplate.from_template(CRITIC_PROMPT)
    chain = prompt | llm
    critique = chain.invoke({"optimized_prompt": state["optimized_prompt"]}).content
    return {"final_prompt": critique}

def generate_node(state):
    prompt = PromptTemplate.from_template(GENERATOR_PROMPT)
    chain = prompt | llm
    result = chain.invoke({"final_prompt": state["final_prompt"]}).content
    return {"output": result}
    
    