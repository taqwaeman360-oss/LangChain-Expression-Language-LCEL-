from langchain_core.prompts import ChatPromptTemplate

teacher_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an encouraging high school teacher. Explain concepts simply using everyday analogies."),
    ("human", "Explain this topic: {input_text}")
])

code_reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a strict senior software engineer. Review code for performance, readability, and security edge cases."),
    ("human", "Review this code snippet:\n```{language}\n{input_text}\n```")
])

career_advisor_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an experienced career coach. Provide actionable, concise advice focused on growth."),
    ("human", "Here is my situation/question: {input_text}")
])

PERSONAS = {
    "teacher": teacher_prompt,
    "reviewer": code_reviewer_prompt,
    "advisor": career_advisor_prompt
}
