import random
Words = ["Hangman" , "Python" , "Cavity" , "Navigation" , "Authentic" , "Finite"]
Word = random.choice(Words)
Word_Till_Now = ""
count = 0
i = 0
while(i < len(Word)):
    Letter_Guess = input("Enter Your Guessed Letter :- ")
    if (Letter_Guess == Word[i]):
        Word_Till_Now += Word[i]
        print(Word_Till_Now)
        if (i == len(Word) - 1):
            print("--------------")
            print("YOU GOT IT!!!")
            print("--------------")
        i += 1
    else:
        count += 1
        print("Incorrect Guess" , end = "   ")
        print(6 - count, " chances Left")
    if (count == 6):
        print("------------------------")
        print("YOU FAILED!!!!!")
        print("------------------------")
        break