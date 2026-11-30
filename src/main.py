import json

def normalize_logs(logs: list) -> dict:
    """Converts a list of heterogeneous logs into a unified dictionary."""
    unified = {}
    for log in logs:
        if 'xml' in log:
            unified.update(parse_xml(log['xml']))
        elif 'json' in log:
            unified.update(parse_json(log['json']))
    return unified

def parse_xml(xml: str) -> dict:
    """Parses XML log and returns a dictionary."""
    # Simplified XML parsing logic
    return {'xml_data': xml}

def parse_json(json_str: str) -> dict:
    """Parses JSON log and returns a dictionary."""
    # Simplified JSON parsing logic
    return {'json_data': json.loads(json_str)}

def demo() -> dict:
    """Runs normalization on small sample data."""
    logs = [
        {'xml': '<test>XML1</test>'},
        {'json': '{"test": "JSON1"}'}
    ]
    return normalize_logs(logs)

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
