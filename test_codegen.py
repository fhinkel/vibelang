from ast_nodes import *
from codegen import CodeGen

def test_codegen():
    print("Testing CodeGen...")
    # fn add(x: int, y: int) -> int:
    #     return x + y
    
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

    codegen = CodeGen()
    codegen.visit(func_def)
    
    print("Generated LLVM IR:")
    print(codegen.module)

if __name__ == "__main__":
    test_codegen()
