import random
from hangman_art import stages
from hangman_art import logo
import requests
from hangman_words import word_list2
def get_related_word(keyword):
    url = f"https://api.datamuse.com/words?ml={keyword}&max=20"
    response = requests.get(url)
    data = response.json()
    words = [item['word'] for item in data]
    return words



heart=["❤","♡"]

print(logo)
win=0
loss=0

play_again='y'
while (play_again=='y'):
    lives = 6
    category=input("Enter category of random words:")
    word_list= get_related_word(category)
    if (not word_list):
        chosen_word=random.choice(word_list2)
    else:
        chosen_word = random.choice(word_list)
    

    placeholder = ""
    word_length = len(chosen_word)
    for position in range(word_length):
        placeholder += "_ "
    print("Word to guess: " + placeholder)

    game_over = False
    correct_letters = []

    while not game_over:
        print("****************************{lives} LIVES LEFT****************************")
        guess = input("Guess a letter: ").lower()

   
        display = ""
        if guess in correct_letters:
            print(f"{guess} letter already guessed")

        for letter in chosen_word:
            if letter == guess:
                display += letter
                correct_letters.append(guess)
            elif letter in correct_letters:
                display += letter
            else:
                display += "_ "

        print("Word to guess: " + display)



        if guess not in chosen_word:
            print(f"{guess} not in word.You lose a life")
            lives -= 1

            if lives == 0:
                game_over = True
                loss+=1

           
                print(f'''***********************YOU LOSE**********************
                                    THE CORRECT WORD IS :{chosen_word}''')


        if "_" not in display:
            game_over = True
            win+=1
            print("****************************YOU WIN****************************")

    
        print(stages[lives])
        print((heart[0]+" ")*lives+(heart[1]+' ')*(6-lives))
    play_again=input("Do you want to play again?(y/n):")
    if(play_again=='n'):
        x=input("Do you want to save score(y/n):")
        if(x.lower()=='y'):
            name=input("Enter your name:")
            with open("score.txt","a") as f:
                f.write(f"name:{name}  wins:{win}:  loss:{loss}\n")        
    else:continue


