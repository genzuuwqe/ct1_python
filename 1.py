import random
def random_year ():
    return random.randint(1930,1950)
def main():
    print ("ЧЕГО СКАЗАТЬ ТО ХОТЕЛ,МИЛОК?!")
    counter = 0
    while True:
        user_input = input("> ")
        if user_input == "ПОКА!":
            counter += 1
            if counter == 3:
                print("ДО СВИДАНИЯ, МИЛЫЙ!")
                break
            else:   
                year = random_year()
                print(f"НЕТ НИ РАЗУ С {year} ГОДА!")
        else:
            counter = 0
            if user_input and user_input.isupper():
                year = random_year()
                print (f"НЕТ, НИ РАЗУ С {year} ГОДА!")
            else:
                print ("АСЬ?! ГОВОРИ ГРОМЧЕ, ВНУЧЕК!")
main()