from __future__ import absolute_import, division, print_function, unicode_literals

import re
from collections import OrderedDict

import yaml

from .compat import str
from .loader import hash_key

class OrderedIndentlessDumper(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super(OrderedIndentlessDumper, self).increase_indent(flow, indentless)

class OrderedDumper(yaml.SafeDumper):
    def increase_indent(self, flow=False, indentless=False):
        return super(OrderedDumper, self).increase_indent(flow, False)

yaml_value_annotation_re = re.compile(r"^__yq_(?P<type>tag|style)_(?P<key>.+)__$")
yaml_item_annotation_re = re.compile(r"^__yq_(?P<type>tag|style)_(?P<key>\d+)_(?P<value>.+)__$")
def get_dumper(use_annotations=False, indentless=False):
    """TODO: Implement this function"""
    if indentless:
        return OrderedIndentlessDumper
    else:
        return OrderedDumper
    return dumper
