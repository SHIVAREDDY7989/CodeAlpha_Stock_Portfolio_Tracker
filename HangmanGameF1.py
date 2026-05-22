import random
stages = ['''
    ------------+
        |        |
                 |
                 |
                 |
                 |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
                 |
                 |
                 |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
        |        |
                 |
                 |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
       /|        |
                 |
                 |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
       /|\       |
                 |
                 |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
       /|\       |
       /         |
                 |
    ------------+
''', '''
    ------------+
        |        |
        O        |
       /|\       |
       / \       |
                 |
    ------------+
''']

b = ["python", "coding", "gaming", "laptop", "hacker"]
word = random.choice(b)
leng = len(word)
Entry = ""
lst = ["_"] * leng
print("--------------------------------------")
print("        Game is Starting")
print("--------------------------------------")
print(" ".join(lst))
j = 0
lscnt = 0
while lscnt != 6 :
    if "_" not in lst:
        break
    char = input("Guess the letter : ").lower()

    if char in word:
        if char in lst:
            print("Already guessed that correct letter! Try another.")
            continue         
        for n in range(leng):
            if char == word[n]:
                lst[n] = char
                j+=1
                
        print(" ".join(lst))
        print("Correct Guess..")
        
    else:
        if char in Entry:
            lscnt += 1
            print("Already Guessed letter! Try another letter..")
            print(stages[lscnt])
            continue
        Entry += char
        lscnt += 1
        print(stages[lscnt])
        print("Incorrect Guess..")

if "_" not in lst:
    print("Congratulations, You Win!")
    print("--------------------------------------")
    print("          Game Over")
    print("--------------------------------------")
else:
    print(f"You Lose.... The word was: {word}")
    print("--------------------------------------")
    print("          Game Over")
    print("--------------------------------------")
    
    
    
    
    
    
    
    