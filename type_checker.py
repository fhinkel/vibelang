from typing import Dict, Any, Optional, List, Tuple
from ast_nodes import *

class SymbolTable:
    def __init__(self):
        self.functions: Dict[str, Tuple[List[Tuple[str, str]], str]] = {} # name -> (params, return_type)

    def add_function(self, name: str, params: List[Tuple[str, str]], return_type: str):
        if name in self.functions:
            raise Exception(f"Function {name} already defined")
        self.functions[name] = (params, return_type)

    def get_function(self, name: str) -> Optional[Tuple[List[Tuple[str, str]], str]]:
        return self.functions.get(name)

class TypeCheckerPass1(NodeVisitor):
    """
    Pass 1: Collect function signatures.
    """
    def __init__(self, symbol_table: SymbolTable):
        self.symbol_table = symbol_table

    def visit_FunctionDef(self, node: FunctionDef):
        self.symbol_table.add_function(node.name, node.params, node.return_type)
        # Do not visit body in this pass

    def visit_LetBinding(self, node: LetBinding):
        pass

    def visit_Return(self, node: Return):
        pass

    def visit_BinaryOp(self, node: BinaryOp):
        pass
    
    def visit_Name(self, node: Name):
        pass

    def visit_Literal(self, node: Literal):
        pass

class TypeCheckerPass2(NodeVisitor):
    """
    Pass 2: Validate function bodies.
    """
    def __init__(self, symbol_table: SymbolTable):
        self.symbol_table = symbol_table
        self.current_scope: Dict[str, str] = {} # var_name -> type
        self.current_function_return_type: Optional[str] = None

    def visit_FunctionDef(self, node: FunctionDef):
        self.current_scope = {}
        self.current_function_return_type = node.return_type
        
        # Add params to scope
        for param_name, param_type in node.params:
            self.current_scope[param_name] = param_type
            
        # Visit body
        for stmt in node.body:
            self.visit(stmt)
            
        self.current_function_return_type = None
        self.current_scope = {}

    def visit_LetBinding(self, node: LetBinding):
        inferred_type = self.visit(node.value)
        self.current_scope[node.name] = inferred_type
        return inferred_type

    def visit_Return(self, node: Return):
        val_type = self.visit(node.value)
        if val_type != self.current_function_return_type:
            raise TypeError(f"Return type mismatch: expected {self.current_function_return_type}, got {val_type}")
        return val_type

    def visit_BinaryOp(self, node: BinaryOp):
        left_type = self.visit(node.left)
        right_type = self.visit(node.right)
        
        if left_type != "int" or right_type != "int":
             raise TypeError(f"BinaryOp operands must be int, got {left_type} and {right_type}")
        
        return "int"

    def visit_Name(self, node: Name):
        if node.id not in self.current_scope:
             raise NameError(f"Variable {node.id} not defined")
        return self.current_scope[node.id]

    def visit_Literal(self, node: Literal):
        if isinstance(node.value, int):
            return "int"
        if isinstance(node.value, str):
            return "string"
        return "unknown"
