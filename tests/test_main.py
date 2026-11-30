from src.main import normalize_logs, parse_xml, parse_json, demo

def test_normalize_logs():
    logs = [
        {'xml': '<test>XML1</test>'},
        {'json': '{"test": "JSON1"}'}
    ]
    expected = {'xml_data': '<test>XML1</test>', 'json_data': {'test': 'JSON1'}}
    assert normalize_logs(logs) == expected

def test_parse_xml():
    xml = '<test>XML1</test>'
    expected = {'xml_data': xml}
    assert parse_xml(xml) == expected

def test_parse_json():
    json_str = '{"test": "JSON1"}'
    expected = {'json_data': {'test': 'JSON1'}}
    assert parse_json(json_str) == expected

def test_demo():
    expected = {'json_data': {'test': 'JSON1'}, 'xml_data': '<test>XML1</test>'}
    assert demo() == expected
