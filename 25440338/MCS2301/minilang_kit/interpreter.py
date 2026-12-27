"""Interpreter for MiniLang (Task 4) - TO BE WRITTEN.

scope is 'static' or 'dynamic'. Raise RuntimeErrorML(message) for run-time
errors such as division by zero.

Integer division rounds toward zero, so (0 - 7) / 2 is -3. Python's // rounds
down (-7 // 2 is -4), so do not use it directly for negative operands.
A negative exponent in ^ is a run-time error.
"""
from dataclasses import dataclass

from .ast_nodes import (
    BinOp, Bool, Call, FunDef, If, Let, Neg, Node, Num, Not, Var,
)
from .errors import RuntimeErrorML


@dataclass
class Closure:
    param: str
    body: Node
    defining_env: dict


def evaluate(node: Node, env: dict, scope: str):
    if isinstance(node, Num):
        return node.value

    if isinstance(node, Bool):
        return node.value

    if isinstance(node, Var):
        if node.name not in env:
            raise RuntimeErrorML(f"undefined variable '{node.name}'")
        return env[node.name]

    if isinstance(node, Neg):
        return -evaluate(node.expr, env, scope)

    if isinstance(node, Not):
        return not evaluate(node.expr, env, scope)

    if isinstance(node, Let):
        value = evaluate(node.value, env, scope)
        body_env = dict(env)
        body_env[node.name] = value
        return evaluate(node.body, body_env, scope)

    if isinstance(node, If):
        condition = evaluate(node.cond, env, scope)
        branch = node.then_branch if condition else node.else_branch
        return evaluate(branch, env, scope)

    if isinstance(node, FunDef):
        closure_env = dict(env)
        closure_env[node.name] = None
        closure = Closure(node.param, node.body, closure_env)
        closure_env[node.name] = closure

        rest_env = dict(env)
        rest_env[node.name] = closure
        return evaluate(node.rest, rest_env, scope)

    if isinstance(node, Call):
        if node.name not in env:
            raise RuntimeErrorML(f"undefined function '{node.name}'")
        function = env[node.name]
        if not isinstance(function, Closure):
            raise RuntimeErrorML(f"'{node.name}' is not a function")

        argument = evaluate(node.arg, env, scope)
        call_env = dict(function.defining_env if scope == "static" else env)
        call_env[function.param] = argument
        return evaluate(function.body, call_env, scope)

    if isinstance(node, BinOp):
        if node.op == "and":
            left = evaluate(node.left, env, scope)
            if not left:
                return False
            return bool(evaluate(node.right, env, scope))

        if node.op == "or":
            left = evaluate(node.left, env, scope)
            if left:
                return True
            return bool(evaluate(node.right, env, scope))

        if node.op == "xor":
            left = evaluate(node.left, env, scope)
            right = evaluate(node.right, env, scope)
            return bool(left) != bool(right)

        left = evaluate(node.left, env, scope)
        right = evaluate(node.right, env, scope)

        if node.op == "+":
            return left + right
        if node.op == "-":
            return left - right
        if node.op == "*":
            return left * right
        if node.op == "^":
            if right < 0:
                raise RuntimeErrorML("negative exponent")
            return left ** right
        if node.op == "/":
            if right == 0:
                raise RuntimeErrorML("division by zero")
            quotient = abs(left) // abs(right)
            return -quotient if (left < 0) != (right < 0) else quotient
        if node.op == "%":
            if right == 0:
                raise RuntimeErrorML("division by zero")
            quotient = abs(left) // abs(right)
            remainder = abs(left) - quotient * abs(right)
            return -remainder if left < 0 else remainder
        if node.op == "<":
            return left < right
        if node.op == "<=":
            return left <= right
        if node.op == "==" or node.op == "=":
            return left == right
        if node.op == "!=":
            return left != right

        raise RuntimeErrorML(f"unknown operator '{node.op}'")

    raise RuntimeErrorML(f"unsupported expression: {type(node).__name__}")


def format_value(value) -> str:
    """Format MiniLang booleans and integers for CLI output."""
    if type(value) is bool:
        return "true" if value else "false"
    return str(value)
