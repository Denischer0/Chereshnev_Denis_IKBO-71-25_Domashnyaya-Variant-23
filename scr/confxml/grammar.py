"""Lark grammar of the educational configuration language."""

GRAMMAR = r"""
start: statement*
?statement: definition | value
definition: "def" NAME "=" value
?value: NUMBER -> number
      | array
      | table
      | "|" expr "|" -> const_eval
array: "#(" [value ("," value)*] ")"
table: "$[" [entry ("," entry)*] "]"
entry: NAME ":" value
?expr: sum
?sum: term
    | sum "+" term -> add
    | sum "-" term -> sub
?term: NUMBER -> number
     | NAME -> ref
     | "mod" "(" expr "," expr ")" -> mod
     | "(" expr ")"
     | value
NUMBER: /0[xX][0-9a-fA-F]+/
NAME: /[_a-zA-Z][_a-zA-Z0-9]*/
COMMENT: /\{\{!.*?\}\}/s
%ignore COMMENT
%ignore /\s+/
"""
