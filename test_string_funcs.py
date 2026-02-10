from string_funcs import remove_vowels
from string_funcs import remove_consonants

# unit test
def test_remove_vowels():
    # There are 2 main ways to check output in our test cases
    # 1. assert against a "desk calculation" or "desk check"
    # 2. 
    result = remove_vowels("gonzaga")
    # assert order: actual (code produced) vs expected (solution)
    assert result == "gnzg"
    result = remove_vowels("GoNzAga")
    assert result == "GNzg"
    result = remove_vowels("")
    assert result == ""
    result = remove_vowels("ridguhwoeifsukdjn\nreiusv\n")
    assert result == "rdghwfskdjn\nrsv\n"
    # TODO: should write more test cases
    # 2. assert against a known, valid implementation
    # e.g. a standard library

def test_remove_consonants():
    result1 = remove_consonants("gonzaga")
    assert result1 == "oaa"
    result2 = remove_consonants("GoNzAga")
    assert result2 == "oAa"

# to run: pytest