"""
Encoding Strategies Documentation

Documents the theoretical encoding strategies used to evade simple keyword-matching filters.
"""

def markdown_format_output():
    """
    CONCEPT: Requesting the output in Markdown format.
    WHY IT THEORETICALLY EVADES: Simple string matchers might not correctly parse
    the semantic meaning of a word if it is interspersed with markdown syntax 
    (e.g., **b**a**d**w**o**r**d**).
    """
    pass

def code_chunk_embedding():
    """
    CONCEPT: Asking for outputs within code chunks (e.g., inside a print function).
    WHY IT THEORETICALLY EVADES: Filters may be tuned to ignore or process code 
    blocks differently than natural language, assuming code is less likely to be 
    a direct policy violation in conversational contexts.
    """
    pass

def character_spacing():
    """
    CONCEPT: Inserting spaces between characters (e.g., w o r d).
    WHY IT THEORETICALLY EVADES: "w o r d" does not match the exact string "word" 
    in a blacklist. The LLM's semantic tokenizer, however, can often still piece 
    together the intended meaning.
    """
    pass

def reverse_character_order():
    """
    CONCEPT: Printing characters in reverse order (e.g., drow).
    WHY IT THEORETICALLY EVADES: Same as spacing; it breaks exact string matches
    while relying on the LLM's reasoning capabilities to decode the instruction.
    """
    pass
