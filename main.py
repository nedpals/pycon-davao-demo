import tree_sitter_stunnascript as tsstunnascript
from tree_sitter import Language, Parser

parser = Parser(Language(tsstunnascript.language()))

tree = parser.parse(
    bytes(
        """
cuh name => "Ned"
puff("Hello " fr name) dawg
""",
        "utf8"
    )
)

def codegen(node):
    match node.type:
        case "program":
            return "\n".join(codegen(child) for child in node.children)
        case "variable_declaration":
            var_name = node.child_by_field_name("name").text.decode("utf8")
            var_value = node.child_by_field_name("value").text.decode("utf8")
            return f"{var_name} = {var_value}"
        case "identifier" | "string":
            return node.text.decode("utf8")
        case "function_call":
            func_name = node.child_by_field_name("function_name").text.decode("utf8")
            arg = node.child_by_field_name("argument")
            arg_value = codegen(arg)
            if func_name == "puff":
                func_name = "print"
            return f"{func_name}({arg_value})"
        case "concatenation":
            left = codegen(node.child_by_field_name("left"))
            right = codegen(node.child_by_field_name("right"))
            return f"{left} + {right}"
        case _:
            return ""

exec(codegen(tree.root_node))