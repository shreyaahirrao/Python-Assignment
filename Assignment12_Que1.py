def Character(ch):
    if ch in "aeiouAEIOU":
        print("It is a Vowel")
    else:
        print("It is a Consonant")

def main():
    ch = input("Enter a Character :")

    Character(ch)

if __name__ == "__main__":
    main()
