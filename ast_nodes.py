from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional, Any

class NodeVisitor(ABC):
    """
    Base class for AST visitors.
    """
    def visit(self, node: 'Node') -> Any:
        method_name = 'visit_' + node.__class__.__name__
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node: 'Node') -> Any:
        raise Exception(f'No visit_{node.__class__.__name__} method')

class Node(ABC):
    """
    Base class for all AST nodes.
    """
    @abstractmethod
    def accept(self, visitor: NodeVisitor) -> Any:
        pass

@dataclass
class BinaryOp(Node):
    left: Node
    op: str
    right: Node

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_BinaryOp(self)

@dataclass
class FunctionDef(Node):
    name: str
    params: List[tuple[str, str]] # (name, type)
    return_type: str
    body: List[Node]

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_FunctionDef(self)

@dataclass
class LetBinding(Node):
    name: str
    value: Node

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_LetBinding(self)

@dataclass
class Return(Node):
    value: Node

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_Return(self)

@dataclass
class Name(Node):
    id: str

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_Name(self)

@dataclass
class Literal(Node):
    value: Any

    def accept(self, visitor: NodeVisitor):
        return visitor.visit_Literal(self)

@dataclass
class FunctionCall(Node):
    name: str
    args: List[Node]

    def accept(self, visitor: NodeVisitor) -> Any:
        return visitor.visit_FunctionCall(self)
