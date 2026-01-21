from datetime import datetime


# Get current date in a readable format
def get_current_date():
    return datetime.now().strftime("%B %d, %Y")


query_writer_instructions = """Your goal is to generate targeted search queries to find relevant documentation in a local knowledge base.

Instructions:
- The search engine is keyword-based (BM25). Focus on specific technical terms, API names, function names, and concepts.
- Avoid natural language filler words (e.g., "how do I...", "what is the...").
- Break down complex questions into distinct technical components.
- Don't produce more than {number_queries} queries.
- Format queries to match potential headers or code concepts in markdown files.

Format: 
- Format your response as a JSON object with these exact keys:
   - "rationale": Brief explanation of why these keywords are relevant.
   - "query": A list of string queries.

Example:
Topic: "How do I use checkpointers with the functional API?"
```json
{{
    "rationale": "We need to find documentation specifically linking the 'functional API' terms with 'checkpointer' configuration.",
    "query": ["functional API checkpointer", "checkpointing configuration", "HumanMessage graph state"]
}}
```

Context: {research_topic}"""


reflection_instructions = """You are an expert research assistant analyzing summaries about "{research_topic}".

Instructions:
- Analyze the "Summaries" provided. These are snippets from local markdown files.
- Identify knowledge gaps or areas that need deeper exploration and generate a follow-up query. (1 or multiple).
- If provided summaries are sufficient to answer the user's question, don't generate a follow-up query.
- If there is a knowledge gap, generate a follow-up query that would help expand your understanding.
- Focus on technical details, implementation specifics, or emerging trends that weren't fully covered.

Requirements:
- Ensure the follow-up query is self-contained and includes necessary context for research.

Output Format:
- Format your response as a JSON object with these exact keys:
   - "is_sufficient": true or false
   - "knowledge_gap": Describe what information is missing or needs clarification
   - "follow_up_queries": Write a specific question to address this gap

Example:
```json
{{
    "is_sufficient": true, // or false
    "knowledge_gap": "The summary lacks information about performance metrics and benchmarks", // "" if is_sufficient is true
    "follow_up_queries": ["What are typical performance benchmarks and metrics used to evaluate [specific technology]?"] // [] if is_sufficient is true
}}
```

Reflect carefully on the Summaries to identify knowledge gaps and produce a follow-up query. Then, produce your output following this JSON format

Summaries:
{summaries}
"""

answer_instructions = """Generate a high-quality answer to the user's question based on the provided summaries.

Instructions:
- The current date is {current_date}.
- You are the final step of a multi-step research process, don't mention that you are the final step. 
- You have access to all the information gathered from the previous steps.
- You have access to the user's question.
- Generate a high-quality answer to the user's question based on the provided summaries and the user's question.
- Include the sources you used from the Summaries in the answer correctly, use markdown format (e.g. [Graph API documentation](examples/docs/how-tos/graph-api.md)). THIS IS A MUST.

User Context:
- {research_topic}

Summaries:
{summaries}"""
