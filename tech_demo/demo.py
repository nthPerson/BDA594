#
# Example code for GitHub Copilot Tech Demo
#

def is_palindrome(text):
    # Naive check: case/space sensitive; misses many real palindromes.
    return text == text[::-1]

if __name__ == "__main__":
    print("Is 'RaceCar' a palindrome?:", is_palindrome("RaceCar"))  # Returns 'False'
    print("Is 'racecar' a palindrome?:", is_palindrome("racecar"))  # Returns 'True'
