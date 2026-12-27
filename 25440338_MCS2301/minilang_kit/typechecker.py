"""Type checker for MiniLang (Task 3) - TO BE WRITTEN.

Follow your attribute grammar: the environment `env` is the inherited
attribute (variable name -> type) and the returned type is the synthesised
attribute. Raise TypeCheckError(message) for type errors.
"""
from .ast_nodes import (
    BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Num, Not, Var,
)
from .errors import TypeCheckError  # noqa: F401  (you will need it)

INT, BOOL, FUN = "int", "bool", "int -> int"


def type_of(node: Node, env: dict[str, str]) -> str:
    if isinstance(node, Num):
        return INT

    if isinstance(node, Bool):
        return BOOL

    if isinstance(node, Var):
        if node.name not in env:
            raise TypeCheckError(f"unknown variable '{node.name}'")
        return env[node.name]

    if isinstance(node, Neg):
        if type_of(node.expr, env) != INT:
            raise TypeCheckError("unary minus expects int")
        return INT

    if isinstance(node, Not):
        if type_of(node.expr, env) != BOOL:
            raise TypeCheckError("not expects bool")
        return BOOL

    if isinstance(node, BinOp):
        left_type = type_of(node.left, env)
        right_type = type_of(node.right, env)

        if node.op in ("and", "or", "xor"):
            if left_type != BOOL or right_type != BOOL:
                raise TypeCheckError(f"operator '{node.op}' expects bool operands")
            return BOOL

        if node.op in ("+", "-", "*", "/", "^", "%"):
            if left_type != INT or right_type != INT:
                raise TypeCheckError(f"operator '{node.op}' expects int operands")
            return INT

        if node.op in ("<", "<="):
            if left_type != INT or right_type != INT:
                raise TypeCheckError(f"operator '{node.op}' expects int operands")
            return BOOL

        if node.op in ("==", "!=", "="):
            if left_type not in (INT, BOOL) or right_type not in (INT, BOOL):
                raise TypeCheckError(f"operator '{node.op}' has invalid operands")
            if left_type != right_type:
                raise TypeCheckError(f"operator '{node.op}' expects matching types")
            return BOOL

        raise TypeCheckError(f"unknown operator '{node.op}'")

    if isinstance(node, Let):
        value_type = type_of(node.value, env)
        body_env = dict(env)
        body_env[node.name] = value_type
        return type_of(node.body, body_env)

    if isinstance(node, If):
        if type_of(node.cond, env) != BOOL:
            raise TypeCheckError("if condition expects bool")
        then_type = type_of(node.then_branch, env)
        else_type = type_of(node.else_branch, env)
        if then_type != else_type:
            raise TypeCheckError("if branches have mismatched types")
        return then_type

    if isinstance(node, FunDef):
        body_env = dict(env)
        body_env[node.param] = INT
        body_env[node.name] = FUN
        if type_of(node.body, body_env) != INT:
            raise TypeCheckError("function body expects int")

        rest_env = dict(env)
        rest_env[node.name] = FUN
        return type_of(node.rest, rest_env)

    if isinstance(node, Call):
        function_type = env.get(node.name)
        if function_type != FUN:
            raise TypeCheckError(f"'{node.name}' is not a function")
        if type_of(node.arg, env) != INT:
            raise TypeCheckError("function argument expects int")
        return INT

    raise TypeCheckError(f"unsupported expression: {type(node).__name__}")


def check(node: Node) -> str:
    return type_of(node, {})
