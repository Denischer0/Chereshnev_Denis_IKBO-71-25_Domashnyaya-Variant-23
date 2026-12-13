"""Translation-time evaluation of constants."""
import operator


class EvalError(Exception):
    """Semantic error found while evaluating constants."""


BINARY = {"add": operator.add, "sub": operator.sub, "mod": operator.mod}


def _number(value):
    """Return the int inside a number node or raise EvalError."""
    if value[0] != "num":
        raise EvalError("arithmetic is defined for numbers only")
    return value[1]


def _binary(node, env):
    """Evaluate a binary operation or mod() call."""
    left = _number(evaluate(node[1], env))
    right = _number(evaluate(node[2], env))
    try:
        return ("num", BINARY[node[0]](left, right))
    except ZeroDivisionError as exc:
        raise EvalError("mod() by zero") from exc


def _reference(node, env):
    """Return the value of a declared constant."""
    if node[1] not in env:
        raise EvalError("undefined constant: " + node[1])
    return env[node[1]]


def evaluate(node, env):
    """Evaluate nodes recursively, replacing expressions by values."""
    kind = node[0]
    if kind == "ref":
        return _reference(node, env)
    if kind in BINARY:
        return _binary(node, env)
    if kind == "arr":
        return ("arr", [evaluate(i, env) for i in node[1]])
    if kind == "dict":
        return ("dict", [(k, evaluate(v, env)) for k, v in node[1]])
    return node


def run(statements):
    """Process statements in order and return the resulting values."""
    env = {}
    values = []
    for stmt in statements:
        if stmt[0] == "def":
            env[stmt[1]] = evaluate(stmt[2], env)
        else:
            values.append(evaluate(stmt, env))
    return values
