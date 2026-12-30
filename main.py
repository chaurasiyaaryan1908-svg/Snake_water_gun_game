'''
1 for snake 
0 for gun
-1 for water
'''
import random
print('your choices are : s ,g ,w ')
computer = random.choice([-1,0,1])
youstr = input('Enter your choice : ')
youdict = {'s': 1 , 'g': 0 , 'w': -1}
reverseDict = {1:'snake',0:'gun',-1:'water'}
you = youdict[youstr]

# By now we have  2 numbers(variables),you and computer
print(f"you chose {reverseDict[you]}\n computer chose {reverseDict[computer]}")

if (computer == you):
    print('Its a draw')
else:
    if (computer == 1 and you == 0):
        print('you win')
    elif(computer == 1 and you == -1):
        print('you lose')
    elif(computer == -1 and you == 0):
        print('you lose')
    elif(computer == -1 and you == 1):
        print('you win')
    elif(computer == 0 and you == -1):
        print('you win')
    elif(computer == 0 and you == 1):
        print('you lose')
    else:
        print('something went wrong')