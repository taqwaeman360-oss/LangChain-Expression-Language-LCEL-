import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from prompts import PERSONAS

load_dotenv()

# 1. Initialize Model and Parser
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
output_parser = StrOutputParser()

def run_persona_chain(persona_key: str, input_dict: dict):
    prompt_template = PERSONAS.get(persona_key)
    if not prompt_template:
        raise ValueError(f"Persona '{persona_key}' not found.")

    # 2. Construct the LCEL Chain
    chain = prompt_template | model | output_parser

    # 3. Invoke the Chain
    response = chain.invoke(input_dict)
    return response

if __name__ == "__main__":
    print("--- 1. TEACHER PERSONA ---")
    topic = "How does recursion work in programming?"
    teacher_res = run_persona_chain("teacher", {"input_text": topic})
    print(teacher_res)
    print("\n" + "="*50 + "\n")

    print("--- 2. CODE REVIEWER PERSONA ---")
    code_sample = "def fib(n):\n    if n <= 1: return n\n    return fib(n-1) + fib(n-2)"
    reviewer_res = run_persona_chain("reviewer", {"language": "python", "input_text": code_sample})
    print(reviewer_res)
    print("\n" + "="*50 + "\n")

    print("--- 3. CAREER ADVISOR PERSONA ---")
    career_q = "How do I transition from QA Testing to AI Engineering?"
    advisor_res = run_persona_chain("advisor", {"input_text": career_q})
    print(advisor_res)
