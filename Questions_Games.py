print("| Welcome to my computer  quiz games |")

play= input("Do you need to play? ")
score= 0


if play.lower() != "yes":
    quit()
print("okey let's play:) ")
answer=input("What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("correct! ")
    score += 1
else:
    print("Incorrect! ")
answer=input("What does GPU stand for? ")
if answer.lower() == "graphics processing unit":
    print("Correct!")
    score += 1 
else:
    print("Incorrect!")
answer=input("What does RAM stand for? ")
if answer.lower() == "random access memory":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
answer=input("What does PSU stand for? ")
if answer.lower() == "power supply":
    print("Correct!")
    score += 1
else:
    print("Incorrect!")
print('|_______________________________')
print("You got "+str(score) + " questions correct!")
print("You got "+str((score / 4)* 100) + " %.")



