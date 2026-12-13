"""Command line interface."""
import argparse
import sys

from lark.exceptions import LarkError

from confxml.evaluator import EvalError, run
from confxml.parser import parse
from confxml.xmlout import to_xml


def translate(text):
    """Translate config language text into an XML string."""
    return to_xml(run(parse(text)))


def build_parser():
    """Create the argument parser."""
    parser = argparse.ArgumentParser(prog="confxml")
    parser.add_argument("--input", required=True, help="source file")
    parser.add_argument("--output", required=True, help="XML file")
    return parser


def main(argv=None):
    """Run the tool and return the process exit code."""
    args = build_parser().parse_args(argv)
    with open(args.input, encoding="utf-8") as src:
        text = src.read()
    try:
        result = translate(text)
    except (LarkError, EvalError) as exc:
        print("Error: " + str(exc), file=sys.stderr)
        return 1
    with open(args.output, "w", encoding="utf-8") as dst:
        dst.write(result)
    return 0
