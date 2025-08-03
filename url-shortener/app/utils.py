import string
import random
import re

def generate_short_code(length=6):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

def is_valid_url(url):
    regex = re.compile(
        r'^(http|https)://'  
        r'(\w+(\-\w+)*\.)+'
        r'[a-z]{2,}'
        r'(:\d+)?'
        r'(\/\S*)?$',
        re.IGNORECASE)
    return re.match(regex, url) is not None
