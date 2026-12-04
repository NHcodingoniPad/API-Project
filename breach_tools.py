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
    skipped = 0
    for entry in data:
        if isinstance(entry,dict) and all(field in entry for field in REQUIRED_FIELDS):
            result.append(entry)
        else:
            skipped += 1
    if skipped:
        print(f"WARNING: {skipped} entries skipped - missing fields")
    return result

def filter_breaches(breaches, sort_by = "newest", limit = 10):
    """filter a list of breaches based on a sort by name and return it within a limit"""
    if sort_by == "newest":
        ordered = sorted(breaches, key = lambda x: x["BreachDate"], reverse = True)
    elif sort_by == "biggest":
        ordered = sorted(breaches, key = lambda x: x["PwnCount"], reverse = True)
    else:
        ordered = list(breaches)
    return ordered[:limit]

