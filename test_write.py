import base64, urllib.request, urllib.error, urllib.parse, json, ssl

from r365_config import R365_CRED as cred
auth = base64.b64encode(cred).decode()