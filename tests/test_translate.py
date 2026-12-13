"""Tests for every construct of the language."""
import pytest
from lark.exceptions import LarkError

from confxml.cli import main, translate
from confxml.evaluator import EvalError


def test_hex_number():
    """Hex numbers become decimal <number> elements."""
    assert "<number>255</number>" in translate("0xFF")


def test_array_and_nesting():
    """Arrays may be empty and nested."""
    out = translate("#(0x1, #(0x2, 0x3), #())")
    assert out.count("<array>") == 2
    assert "<array />" in out
    assert "<number>3</number>" in out


def test_dict_and_nesting():
    """Dictionaries contain entries and nested values."""
    out = translate("$[a: 0x1, b: #(0x2), c: $[d: 0x3]]")
    assert '<entry name="b">' in out
    assert '<entry name="d">' in out


def test_multiline_comment():
    """Comments are ignored."""
    assert "<number>1</number>" in translate("{{!\nnote\n}} 0x1")


def test_def_and_eval_infix():
    """Constants are declared and used in infix expressions."""
    out = translate("def x = 0xA\n|x + 0x1|")
    assert "<number>11</number>" in out


def test_subtraction_and_mod():
    """Subtraction and mod() work and can be nested."""
    out = translate("|mod(0xA - 0x1, 0x4) + 0x1|")
    assert "<number>2</number>" in out


def test_constant_inside_containers():
    """Constants are substituted inside arrays and dicts."""
    out = translate("def a = 0x2\n#(|a|, $[k: |a + a|])")
    assert "<number>4</number>" in out


def test_constant_holds_array():
    """A constant may hold any value."""
    out = translate("def l = #(0x1)\n$[x: |l|]")
    assert "<array>" in out


@pytest.mark.parametrize("text", ["#(0x1", "def = 1", "$[a 0x1]", "0xZZ"])
def test_syntax_errors(text):
    """Syntax errors raise parser exceptions."""
    with pytest.raises(LarkError):
        translate(text)


@pytest.mark.parametrize("text", ["|y|", "|mod(0x1, 0x0)|"])
def test_semantic_errors(text):
    """Undefined names and mod by zero raise EvalError."""
    with pytest.raises(EvalError):
        translate(text)


def test_cli(tmp_path):
    """CLI reads the input file and writes the output file."""
    src = tmp_path / "a.conf"
    dst = tmp_path / "a.xml"
    src.write_text("def x = 0x5\n|x|", encoding="utf-8")
    assert main(["--input", str(src), "--output", str(dst)]) == 0
    assert "<number>5</number>" in dst.read_text(encoding="utf-8")


def test_cli_error(tmp_path):
    """CLI returns a non-zero code on bad input."""
    src = tmp_path / "bad.conf"
    src.write_text("#(", encoding="utf-8")
    args = ["--input", str(src), "--output", str(tmp_path / "o.xml")]
    assert main(args) == 1
