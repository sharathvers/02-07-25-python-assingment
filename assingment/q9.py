def is_palindrome(s):
    cleaned = s.replace(' ' ,'').lower()
    if cleaned== cleaned[::-1]:
        print(f"{s} is a a palindrome")
    else:
        print(f"{s} is not a palindrome")
is_palindrome('Racecar')
is_palindrome('Hello')