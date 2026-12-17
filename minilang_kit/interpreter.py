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


def format_value(value) -> str:
    """Print values as required: 7, true or false."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
