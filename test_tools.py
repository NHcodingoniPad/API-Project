#from password_tools import hash_password, split_hash, parse_range_response, get_pwned_count, rate_risk, get_advice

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
    assert get_advice("invalid") != ""


tests = [test_hash_password, test_split_hash, test_parse_range_response,
         test_get_pwned_count, test_rate_risk, test_get_advice]

failed = 0
for test in tests:
    try:
        test()
        print("OK:", test.__name__)
    except AssertionError:
        print("FAILED:", test.__name__)
        failed = failed + 1

if failed == 0:
    print("All tests passed :)")
else:
    print(failed, "test groups failed.")

