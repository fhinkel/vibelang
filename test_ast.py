from ast_nodes import *

class ASTPrinter(NodeVisitor):
    def visit_FunctionDef(self, node: FunctionDef):
        print(f"FunctionDef(name={node.name}, params={node.params}, return_type={node.return_type})")
        print("  Body:")
        for stmt in node.body:
            self.visit(stmt)

    def visit_LetBinding(self, node: LetBinding):
        print(f"  LetBinding(name={node.name})")
        print("    Value:", end=" ")
        self.visit(node.value)
        print()

    def visit_Return(self, node: Return):
        print("  Return:")
        print("    Value:", end=" ")
        self.visit(node.value)
        print()

    def visit_BinaryOp(self, node: BinaryOp):
        print(f"BinaryOp(op='{node.op}')", end="")
        # Simplified printing for inline
        # print("(", end="")
        # self.visit(node.left)
        # print(f" {node.op} ", end="")
        # self.visit(node.right)
        # print(")", end="")

    def visit_Name(self, node: Name):
        print(f"Name({node.id})", end="")

    def visit_Literal(self, node: Literal):
        print(f"Literal({node.value})", end="")

    def visit_FunctionCall(self, node: FunctionCall):
        print(f"FunctionCall(name={node.name}, args=[", end="")
        for i, arg in enumerate(node.args):
            self.visit(arg)
            if i < len(node.args) - 1:
                print(", ", end="")
        print("])", end="")

if __name__ == "__main__":
    # Construct AST for:
    # fn add(x: int, y: int) -> int:
    #     return x + y
    
    # Body: return x + y
    body_stmt = Return(
        value=BinaryOp(
            left=Name("x"),
            op="+",
            right=Name("y")
        )
    )

    func_def = FunctionDef(
        name="add",
        params=[("x", "int"), ("y", "int")],
        return_type="int",
        body=[body_stmt]
    )

    print("Visiting AST for 'add' function:")
    printer = ASTPrinter()
    printer.visit(func_def)
