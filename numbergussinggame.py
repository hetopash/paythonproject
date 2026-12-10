
import random


def easymode():
    while True:
        secret_number = random.randint(1, 100)
        count = 0

        while True:
            guess = int(input("Guess the number: "))
            count += 1

            difference = abs(secret_number - guess)

            if secret_number == guess:
                print("!!Congratulations! You guessed the number in ", count ," tries!!")
                break

            elif difference >= 30:
                if secret_number > guess:
                    print("Guess is Too low!!")
                else:
                    print("Guess is Too high!!")

            elif difference >= 10:
                if secret_number > guess:
                    print("Guess is Low!!")
                else:
                    print("Guess is High!!")

            else:
                if secret_number > guess:
                    print("Guess is Little low!!")
                else:
                    print("Guess is Little high!!")

        choice = input("Do you want to play again [yes/no]: ")

        if choice == "no":
            break




def mediummode():
    while True:
        secret_number = random.randint(1, 1000)

        count = 0
        while True:
            guess = int(input("Guess the number: "))
            count += 1
            difference = abs(secret_number - guess)
       
            if secret_number == guess:
                print("!!Congratulations! You guessed the number in ", count ," tries!!")
                break
            elif difference >= 300:
                if secret_number >  guess:
                    print("Guess isToo low!!")
                else:
                    print("Guess is Too High!!")
       
            elif difference >= 50:
                if secret_number >  guess:
                    print("Guess is Low!!")
                else:
                    print("Guess is High!!")
       
            else:
                if secret_number >  guess:
                    print("Guess is Little Low!!")
                else:
                    print("Guess is Little High!!")
        choice = input("Do you want to play again [yes/no]: ")
        
        if choice == "no":
                    break
       
        
def hardmode():
    while True:
        secret_number =  random.randint(1, 10000)
        count = 0
        while True:
            guess = int(input("Guess the number: "))
            count += 1
    
            difference = abs(secret_number - guess)
    
            if secret_number == guess:
                print("!!Congratulations! You guessed the number in ", count ," tries!!")
                break
            elif difference >= 3000:
                if secret_number >  guess:
                 print("Guess is Too low!!")
                else:
                    print("Guess is Too High!!")
    
            elif difference >= 500:
                if secret_number >  guess:
                 print("Guess is Low!!")
                else:
                    print("Guess is High!!")
    
            else:
                if secret_number <  guess:
                    print("Guess is Little Low!!")
                else:
                    print("Guess is Little High!!")
        choice = input("Do you want to play again [yes/no]: ")
                
        if choice == "no":
            break
        

level = 0
while level !=  4:
    print("1....Easy (1-100)")
    print("2....Medium (1-1000)")
    print("3....Hard (1-10000)")
    print("4....Exit")

    level = int(input("Select Difficulty Level: "))

    match level:
        case 1:
            easymode()
        
        case 2:
            mediummode()
        case 3:
            hardmode()
        case 4:
            print("exited sucessfully")
        case _:
            print("Select from the given options")
