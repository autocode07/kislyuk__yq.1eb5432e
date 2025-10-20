from __future__ import absolute_import, division, print_function, unicode_literals

import yaml
from base64 import b64encode
from collections import OrderedDict
from hashlib import sha224

def hash_key(key):
    return b64encode(sha224(key.encode()).digest()).decode()

class OrderedLoader(yaml.SafeLoader):
    pass

def get_loader(use_annotations=False):
    """TODO: Implement this function"""
    def construct_mapping(loader, node):
        loader.flatten_mapping(node)
        return OrderedDict(loader.construct_pairs(node))
    
    OrderedLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        construct_mapping
    )
    
    return OrderedLoader
