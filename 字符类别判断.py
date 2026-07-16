char=input("Input a character:")
if len(char)==1:
    if char.isdigit():
        print(f"It is a digit.")
    elif char.isalpha():
        print(f"It is a letter.")
    else:
        print(f"It is another character.")
