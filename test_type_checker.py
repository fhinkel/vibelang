from ast_nodes import *
from type_checker import SymbolTable, TypeCheckerPass1, TypeCheckerPass2

def test_valid_code():
    print("Testing valid code...")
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

    sym_table = SymbolTable()
    
    # Pass 1
    pass1 = TypeCheckerPass1(sym_table)
    pass1.visit(func_def)
    print("Pass 1 complete. Symbol table:", sym_table.functions)

    # Pass 2
    pass2 = TypeCheckerPass2(sym_table)
    try:
        pass2.visit(func_def)
        print("Pass 2 complete. Type check passed.")
    except Exception as e:
        print(f"Pass 2 failed: {e}")

def test_type_error():
    print("\nTesting type error...")
    # fn bad_add(x: int, y: int) -> int:
    #     return "hello"
    
    body_stmt = Return(
        value=Literal("hello")
    )

    func_def = FunctionDef(
        name="bad_add",
        params=[("x", "int"), ("y", "int")],
        return_type="int",
        body=[body_stmt]
    )

    sym_table = SymbolTable()
    
    # Pass 1
    pass1 = TypeCheckerPass1(sym_table)
    pass1.visit(func_def)

    # Pass 2
    pass2 = TypeCheckerPass2(sym_table)
    try:
        pass2.visit(func_def)
        print("Pass 2 passed (unexpected).")
    except TypeError as e:
        print(f"Pass 2 failed as expected: {e}")

if __name__ == "__main__":
    test_valid_code()
    test_type_error()
