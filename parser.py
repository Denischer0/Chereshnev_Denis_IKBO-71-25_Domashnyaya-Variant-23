"""Parsing of the source text into a simple tuple based AST."""
from lark import Lark, Transformer

from confxml.grammar import GRAMMAR

HEX_BASE = 16


class AstBuilder(Transformer):
    """Converts a lark tree to nested tuples."""

    def start(self, items):
        """Return the list of top-level statements."""
        return items

    def definition(self, items):
        """Build a constant declaration node."""
        return ("def", str(items[0]), items[1])

    def number(self, items):
        """Build a number node from a hexadecimal literal."""
        return ("num", int(str(items[0]), HEX_BASE))

    def array(self, items):
        """Build an array node."""
        return ("arr", [i for i in items if i is not None])

    def table(self, items):
        """Build a dictionary node."""
        return ("dict", [i for i in items if i is not None])

    def entry(self, items):
        """Build a dictionary entry."""
        return (str(items[0]), items[1])

    def const_eval(self, items):
        """Build a constant evaluation node."""
        return items[0]

    def ref(self, items):
        """Build a constant reference node."""
        return ("ref", str(items[0]))

    def add(self, items):
        """Build an addition node."""
        return ("add", items[0], items[1])

    def sub(self, items):
        """Build a subtraction node."""
        return ("sub", items[0], items[1])

    def mod(self, items):
        """Build a mod() call node."""
        return ("mod", items[0], items[1])


_PARSER = Lark(GRAMMAR, parser="earley")


def parse(text):
    """Parse text and return the AST; raises lark errors on bad syntax."""
    return AstBuilder().transform(_PARSER.parse(text))
