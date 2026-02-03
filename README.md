# VibeLang

VibeLang is a toy programming language compiler that targets LLVM IR. It features a Python-based frontend and uses `llvmlite` for code generation.

## Features

- **Typed Function Definitions**: Define functions with specific parameter and return types.
- **Integer Arithmetic**: Supports basic binary operations (`+`, `-`, `*`).
- **Function Calls**: Ability to call defined functions with arguments.
- **LLVM Backend**: Generates optimized LLVM IR.
- **Indentation-based Syntax**: Clean, readable code structure.

## Project Structure

- `ast_nodes.py`: Defines the Abstract Syntax Tree (AST) nodes.
- `tokenizer.py`: Lexical analysis using Python's `tokenize` module.
- `type_checker.py`: (Work in Progress) Static type analysis.
- `codegen.py`: LLVM IR generation using `llvmlite`.
- `grammar.md`: Formal EBNF grammar specification.

## Setup

### Prerequisites

- Python 3.10+
- LLVM (required by `llvmlite`)

### Installation

1. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install llvmlite
   ```

## Running Tests

You can run the existing tests to verify the compiler's functionality:

```bash
# Test AST structure
python3 test_ast.py

# Test Code Generation for basic functions
python3 test_codegen.py

# Test Function Calls
python3 test_function_call.py
```

## Example Syntax

```vibe
fn add(x: int, y: int) -> int:
    return x + y

fn main() -> int:
    return add(10, 20)
```
