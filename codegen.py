from llvmlite import ir
from ast_nodes import *

class CodeGen(NodeVisitor):
    def __init__(self):
        self.module = ir.Module(name="vibelang_module")
        self.builder = None
        self.func_sym_tab = {} # name -> ir.Function
        self.named_values = {} # name -> ir.Value

    def visit_FunctionDef(self, node: FunctionDef):
        # Determine function type
        # For simplicity, assuming all are i32 for now as per our grammar/tests
        # In a real compiler, we'd map VibeLang types to LLVM types
        
        # Params
        param_types = [ir.IntType(32) for _ in node.params]
        ret_type = ir.IntType(32)
        
        func_type = ir.FunctionType(ret_type, param_types)
        func = ir.Function(self.module, func_type, name=node.name)
        
        # Add to symbol table
        self.func_sym_tab[node.name] = func
        
        # Create entry block
        block = func.append_basic_block(name="entry")
        self.builder = ir.IRBuilder(block)
        
        # Add args to named_values
        self.named_values = {}
        for i, (arg_name, arg_type) in enumerate(node.params):
            arg = func.args[i]
            arg.name = arg_name
            self.named_values[arg_name] = arg
            
        # Visit body
        for stmt in node.body:
            self.visit(stmt)
            
        return func

    def visit_Return(self, node: Return):
        val = self.visit(node.value)
        self.builder.ret(val)
        return val

    def visit_BinaryOp(self, node: BinaryOp):
        lhs = self.visit(node.left)
        rhs = self.visit(node.right)
        
        if node.op == '+':
            return self.builder.add(lhs, rhs, name="addtmp")
        elif node.op == '-':
            return self.builder.sub(lhs, rhs, name="subtmp")
        elif node.op == '*':
            return self.builder.mul(lhs, rhs, name="multmp")
        # Add more ops as needed
        
        raise Exception(f"Unknown binary operator: {node.op}")

    def visit_Name(self, node: Name):
        if node.id in self.named_values:
            return self.named_values[node.id]
        raise Exception(f"Unknown variable name: {node.id}")

    def visit_Literal(self, node: Literal):
        if isinstance(node.value, int):
            return ir.Constant(ir.IntType(32), node.value)
        raise Exception(f"Unsupported literal type: {type(node.value)}")

    def visit_LetBinding(self, node: LetBinding):
        # For now, just evaluate value. 
        # To support local variables properly, we'd need alloca.
        # But for the snippet 'let result = add(...)', it's top level?
        # Or inside function?
        # If inside function, we need alloca.
        # If top level, it's a global variable.
        # For this task, let's assume simple expression evaluation for now
        # or implement alloca if needed.
        # The snippet `let result = add(5, 10)` is top level.
        # Top level statements in LLVM are usually global variables or inside a main function.
        # Let's skip top-level let for the specific `add` function compilation task
        # unless requested. The user asked to compile the `add` function.
        pass

    def visit_FunctionCall(self, node: FunctionCall):
        func_name = node.name
        if func_name not in self.func_sym_tab:
             raise Exception(f"Function {func_name} is not defined")
        
        func = self.func_sym_tab[func_name]
        
        args = []
        for arg in node.args:
            args.append(self.visit(arg))
            
        return self.builder.call(func, args, name="calltmp")
