LangChain Expression Language (LCEL) is a declarative syntax designed to build production-ready chains without changing code. It uses the pipe operator (|) to seamlessly route data from one component to the next.

Runnables:

In LCEL, almost every component (prompts, models, parsers) implements the Runnable interface. This standardizes methods like .invoke(), .stream(), and .batch(), making components modular and interchangeable.

## The Core Flow (Prompt | Model | OutputParser):

Data flows left-to-right through pipe operators. A prompt formats inputs into prompt values, passes them to the model to generate a message, and an output parser cleans up the final text output.

Refactored Code Implementation
Here is a clean implementation using langchain-core and langchain-openai (or langchain-anthropic / langchain-google-genai).

Project Structure (Bonus Setup)
Plaintext
lcel-app/
├── main.py
├── prompts.py
├── .env
└── README.md
