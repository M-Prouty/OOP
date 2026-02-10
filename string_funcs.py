def remove_vowels(phrase: str) -> str:
    """
    Takes a string as input, makes a copy and removes the vowels from the copy, returns the copy
    
    :param phrase: any string
    :type phrase: str
    :return: the phrase without the vowels
    :rtype: str
    """
    new_str = ""
    for letter in phrase:
        if letter not in "aeiouAEIOU":
            new_str += letter
    return new_str

def remove_consonants(phrase: str) -> str:
    """
    Takes a string as input, makes a copy and removes the consonants from the copy, returns the copy
    
    :param phrase: any string
    :type phrase: str
    :return: the phrase without the consonants
    :rtype: str
    """
    new_str = ""
    for letter in phrase:
        if letter in "aeiouAEIOU":
            new_str += letter
    return new_str

def main():
    print("Removing vowels: ")
    print(remove_vowels("callie"))
    print(remove_vowels("aeiou"))
    print(remove_vowels("Gonzaga"))
    print(remove_vowels("whatever"))
    print(remove_vowels("u3ghea8s9douhk 34qewrfdsoihjans"))
    print(remove_vowels("OISADHKSVBCNX"))
    print(remove_vowels(""))
    print()
    print("Removing consonants: ")
    print(remove_consonants("callie"))
    print(remove_consonants("aeiou"))
    print(remove_consonants("Gonzaga"))
    print(remove_consonants("whatever"))
    print(remove_consonants("u3ghea8s9douhk 34qewrfdsoihjans"))
    print(remove_consonants("OISADHKSVBCNX"))
    print(remove_consonants(""))

main()

# a unit test is a function that tests another function for correctness
# a unit test is comprised of one or more test cases
# test cases should include simple/common input/output pairs (e.g. "happy path")
# test cases should also include complex/rare input/output pairs (e.g. edge cases)
    # thinking about the edge cases is more of an art than a science
# test cases are built using assert statements
# assert (aka check) a statement is true
# if the statement is true, then execution continues as normal
# if the statement is false, the assert functionality is going to stop the execution through crashing the program (throws an AssertionError)
# example
assert 3 == 3
print("after assert")

# we are going to the use the pytest testing framework
# test modules and unit tests start with test_

