from password_tools import hash_password, split_hash, parse_range_response, get_pwned_count, rate_risk, get_advice, has_all_char_types, generate_password
from breach_tools import parse_breaches, filter_breaches
from main import is_valid_password, build_report_text
import traceback

def test_hash_password():
    assert hash_password("password") == "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"
    assert len(hash_password("Test123!")) == 40
    assert hash_password("Test123!") == hash_password("Test123!")
    assert len(hash_password("")) == 40
    assert hash_password("Test123!") == hash_password("Test123!").upper()


def test_split_hash():
    prefix, suffix = split_hash("5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8")
    assert prefix =="5BAA6"
    assert suffix == "1E4C9B93F3F0682250B6CF8331B7EE68FD8"
    assert len(prefix) == 5
    assert len(suffix) == 35
    assert prefix + suffix == "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8"

def test_parse_range_response():
    assert parse_range_response("ABC:10") == {"ABC": 10}
    assert parse_range_response("ABC:10\nDEF:3") == {"ABC": 10, "DEF": 3}
    assert parse_range_response("abc:10") == {"ABC": 10}
    assert parse_range_response("ABC:10\r\n") == {"ABC": 10}

    assert parse_range_response("ABC:10\nkaputt") == {"ABC": 10}        #kaputte lines werden übersprungen
    assert parse_range_response("ABC:10\nDEF:xyz") == {"ABC": 10}

    assert parse_range_response("") is None          #nichts brauchbares gibt none
    assert parse_range_response("   ") is None
    assert parse_range_response(None) is None
    assert parse_range_response("kaputt\nDEF:xyz") is None

def test_get_pwned_count():
    counts = {"ABC": 10, "DEF": 0}
    assert get_pwned_count("ABC", counts) == 10
    assert get_pwned_count("XYZ", counts) == 0
    assert get_pwned_count("ABC", {}) == 0


def test_rate_risk():
    assert rate_risk(-1) == "invalid"
    assert rate_risk(0) == "not found"
    assert rate_risk(1) == "weak"
    assert rate_risk(500) == "weak"
    assert rate_risk(999) == "weak"
    assert rate_risk(1000) == "compromised"
    assert rate_risk(5000000) == "compromised"

def test_get_advice():
    assert get_advice("invalid") != ""
    assert "does not mean safe" in get_advice("not found")
    assert get_advice("weak") != get_advice("compromised")
    assert get_advice("quatsch") == "Something went wrong. Please try again."
    assert get_advice("not found") != ""
    assert get_advice("weak") != ""
    assert get_advice("compromised") != ""

def test_has_all_char_types():
    assert has_all_char_types ("Abc123!xs") is True
    assert has_all_char_types ("abc123!") is False
    assert has_all_char_types("ABC123!") is False
    assert has_all_char_types("AbcDef!") is False
    assert has_all_char_types("Abc123") is False
    assert has_all_char_types("") is False

def test_generate_password():
    assert len(generate_password()) == 16
    assert len(generate_password(24)) == 24
    assert has_all_char_types(generate_password())
    assert generate_password != generate_password()
    try:
        generate_password(8)
        assert False, "ValueError expected"
    except ValueError:
        pass

def test_is_valid_password():
    assert is_valid_password("") is False
    assert is_valid_password("   ") is False
    assert is_valid_password("da_de_du") is True

BREACHES = [
    {"Name": "A", "BreachDate": "2024-03-02", "PwnCount": 187},
    {"Name": "B", "BreachDate": "2020-05-01", "PwnCount": 4321},
    {"Name": "C", "BreachDate": "2024-10-13", "PwnCount": 55}
]

def test_parse_breaches():
    assert parse_breaches("not json") is None
    assert parse_breaches("[]") == []
    assert parse_breaches('{"Name": "A"}') is None
    missing = '{"Name": "A", "BreachDate": "2020-12-20"}'
    assert len(parse_breaches(missing)) == 0
    ok = '{"Name": "A", "BreachDate": "2020-12-20", "PwnCount": 5}'
    assert parse_breaches(ok)[0]["Name"] == "A"

def test_filter_breaches():
    assert filter_breaches(BREACHES, "newest",1)[0]["Names"] == "C"
    assert filter_breaches(BREACHES, "biggest",1)[0]["Names"] == "B"
    assert len(filter_breaches(BREACHES, "newest",3)) == 3
    assert len(filter_breaches([], "biggest",3)) == []

def test_build_report_text():
    result={"count":5, "rating": "weak", "advice": "Change it"}
    text = build_report_text(result)
    assert "Times found in Breaches: 5" in text
    assert "Rating: weak" in text


if __name__ == "__main__":
    tests = [test_hash_password, test_split_hash, test_parse_range_response,
             test_get_pwned_count, test_rate_risk, test_get_advice, test_has_all_char_types,
             test_generate_password, test_is_valid_password, test_parse_breaches, test_filter_breaches,
             test_build_report_text]

    failed = 0
    for test in tests:
        try:
            test()
            print("OK:", test.__name__)
        except AssertionError:
            print("FAILED:", test.__name__)
            traceback.print_exc()
            failed = failed + 1

    if failed == 0:
        print("All tests passed :)")
    else:
        print(failed, "test groups failed.")

