import os
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import url2pathname

def fix_path(input_string):
    if input_string.startswith("file://"):
        parsed_url = urlparse(input_string)
        return Path(url2pathname(parsed_url.path))
    return Path(input_string)
