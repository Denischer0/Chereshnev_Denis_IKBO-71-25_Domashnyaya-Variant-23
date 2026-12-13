"""XML serialization of evaluated values."""
from xml.etree.ElementTree import Element, SubElement, indent, tostring


def _fill(parent, value):
    """Append the XML representation of value to parent."""
    kind = value[0]
    if kind == "num":
        SubElement(parent, "number").text = str(value[1])
    elif kind == "arr":
        node = SubElement(parent, "array")
        for item in value[1]:
            _fill(node, item)
    else:
        node = SubElement(parent, "dict")
        for key, item in value[1]:
            _fill(SubElement(node, "entry", name=key), item)


def to_xml(values):
    """Return an XML document string for the list of values."""
    root = Element("config")
    for value in values:
        _fill(root, value)
    indent(root)
    return tostring(root, encoding="unicode") + "\n"
