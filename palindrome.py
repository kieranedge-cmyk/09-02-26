print("Welcome to Palindrome Checker!")
x = input("PLEASE ENTER A WORD OR PHRASE: ")
cleaned = "".join(x.split()).lower()
if cleaned == cleaned[::-1]:
    print("It's a palindrome!") 
else:    print("It's not a palindrome.")
