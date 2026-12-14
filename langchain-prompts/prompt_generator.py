from langchain_core.prompts import PromptTemplate

# template
# what is does :
# It defines a structured prompt template for summarizing research papers with specific explanation style and length requirements.
# The template includes placeholders for the paper title, explanation style, and explanation length, which will be filled at runtime.
# this will save the template to a JSON file for later use, allowing it to be loaded and reused without redefining it each time

template = PromptTemplate(
    template="""
Please summarize the research paper titled "{paper_input}" with the following specifications:
Explanation Style: {style_input}  
Explanation Length: {length_input}  
1. Mathematical Details:  
   - Include relevant mathematical equations if present in the paper.  
   - Explain the mathematical concepts using simple, intuitive code snippets where applicable.  
2. Analogies:  
   - Use relatable analogies to simplify complex ideas.  
If certain information is not available in the paper, respond with: "Insufficient information available" instead of guessing.  
Ensure the summary is clear, accurate, and aligned with the provided style and length.
""",
input_variables=['paper_input', 'style_input','length_input'],
validate_template=True
)

template.save('template.json')