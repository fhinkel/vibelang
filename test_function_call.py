from ast_nodes import *
from codegen import CodeGen
import llvmlite.binding as llvm

def test_function_call():
    print("Testing Function Call CodeGen...")
    
    # Define 'add' function
    # fn add(x: int, y: int) -> int: return x + y
    add_body = Return(
        value=BinaryOp(
            left=Name("x"),
            op="+",
            right=Name("y")
        )
    )
    add_func = FunctionDef(
        name="add",
        params=[("x", "int"), ("y", "int")],
        return_type="int",
        body=[add_body]
    )

    # Define 'main' function that calls 'add'
    # fn main() -> int: return add(10, 20)
    call_expr = FunctionCall(
        name="add",
        args=[Literal(10), Literal(20)]
    )
    main_body = Return(value=call_expr)
    
    main_func = FunctionDef(
        name="main",
        params=[],
        return_type="int",
        body=[main_body]
    )

    codegen = CodeGen()
    
    # Visit 'add' first to register it
    codegen.visit(add_func)
    
    # Visit 'main' which calls 'add'
    codegen.visit(main_func)
    
    print("Generated LLVM IR:")
    print(codegen.module)
    
    # Basic validation of the string output
    ir_str = str(codegen.module)
    # LLVM might quote the function name like @"add"
    if 'call i32 @"add"(i32 10, i32 20)' in ir_str or 'call i32 @add(i32 10, i32 20)' in ir_str:
        print("SUCCESS: Function call found in IR.")
    else:
        print("FAILURE: Function call NOT found in IR.")

if __name__ == "__main__":
    test_function_call()
