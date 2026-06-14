from string_utils import reverse_string, is_palindrome


def test_reverse_string():
    assert reverse_string("abc") == "cba"


def test_is_palindrome():
    assert is_palindrome("Ana") is True
    assert is_palindrome("abc") is False
