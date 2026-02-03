import tokenize
import io

def tokenize_vibelang(code):
    """
    Tokenizes VibeLang code using Python's tokenize library.
    """
    # Python's tokenize expects bytes
    tokens = list(tokenize.tokenize(io.BytesIO(code.encode('utf-8')).readline))
    
    # Filter out encoding token and endmarker if desired, 
    # but for now let's just return them all to see what we get.
    # We might want to filter out COMMENT or NL if they are not needed, 
    # but significant indentation relies on them.
    
    return tokens

def print_tokens(tokens):
    for token in tokens:
        print(f"Type: {tokenize.tok_name[token.type]}, String: {repr(token.string)}, Start: {token.start}, End: {token.end}")

if __name__ == "__main__":
    snippet = """fn add(x: int, y: int) -> int:     return x + y
let result = add(5, 10)
"""
    print("Tokenizing snippet:")
    print(snippet)
    print("-" * 20)
    
    try:
        tokens = tokenize_vibelang(snippet)
        print_tokens(tokens)
    except tokenize.TokenError as e:
        print(f"Tokenization failed: {e}")
