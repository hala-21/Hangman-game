word = "Aho"
lives = 3


def dang():
    global lives
    lives -= 1
    print("Try again 😒")
    

print("Hi 😊 \nDo you think you can get that word consist of 3 letters !!😉 \n")

if lives != 0 :
     for index in range(len(word)):
        ln = input(print("\n Can you guess the letter number {} ".format(index+1)))
        if ln == word[index].lower():
              #ln = input(print("\n Can you guess the letter number {} ".format(index+1)))
              print("\n Correct ")
              index +=1
              continue
             

        elif ln != word[index].lower():
               
               dang()
               #index -=1
               ln = input(print("\n Can you guess the letter number {} ".format(index+1)))
               continue 
 
if lives == 0 :
       print("You didn't do it ! BAKAAAAAA")


 
if lives != 0 and index >= 3 :

     print("You did it ! 🎉🎉 \n The word is AHO")     
     