"""processing the breach catalog (JSON)"""
import json

REQUIRED_FIELDS = ("Name","BreachDate","PwnCount")

def parse_breaches(text):
    """Returns a list of breach objects"""
    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        print("Invalid JSON")
        return None
    if not isinstance(data,list):
        print("Invalid data format")
        return None
    result= []
    for entry in data:
        if isinstance(entry,dict) and all(field in entry for field in REQUIRED_FIELDS):
            result.append(entry)
    return result

def filter_breaches(breaches, sort_by = "newest", limit = 10):
    if sort_by == "newest":
        ordered = sorted(breaches, key = lambda x: x["BreachDate"], reverse = True)
    elif sort_by == "biggest":
        ordered = sorted(breaches, key = lambda x: x["PwnCount"], reverse = True)
    else:
        ordered = list(breaches)
    return ordered[:limit]

