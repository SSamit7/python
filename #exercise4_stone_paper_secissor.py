import random
def game():
    print("Welcome to our Game of rock , paper and sissor")
    print("paper > rock and sissor > paper")
    print("rock > sissor")
    print(" ")
    print("1. rock \n 2.Paper \n 3.sissor\n")
    win=0
    draw=0
    
    while True :  
     your_choice =input("Enter your choice (rock,paper,sissor)")
     computer_choice=random.choice(["rock","paper","sissor"])
    
     print(f"{your_choice} Vs  {computer_choice}")
        
     if (your_choice == computer_choice):
         print("Game is draw")
         draw +=1
        
     elif your_choice == "rock" and computer_choice == "sissor":
         print("You Won The Game ")
         win+=1
        
     elif your_choice == "paper" and computer_choice == "rock":
         print("you won the game")
         win+=1
        
     elif your_choice == "sissor" and computer_choice == "paper":
         print("you won the game")
         win+=1
        
     print(f"You played {win +1} and win the {win} ")  
     break
    else :
      print("You Lost The match")
     
 
game()
print("The Game Stopped Because You Lost the game ")
print("This Program Runs Smooth And its is Good ")