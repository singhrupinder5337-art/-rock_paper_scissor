import random
computer=random.choice([1,-1,0  ])
print("chosse one from rock, paper, scissors")
youstr=input("enter your choice: ")
youdict={"rock":1,"paper":-1,"scissors":0}
reversrdict={1:"rock",-1:"paper",0:"scissors"}
you=youdict[youstr]
print(f" you choose {reversrdict[you]} computer choose {reversrdict[computer]}")
if (you==computer):
    print("draw")
else:
    if(computer==-1 and you==1):
        print("you win")
    elif(computer==1 and you ==-1):
        print("you lose")
    elif(you==0 and computer ==-1):
        print("you win")
    elif(you==-1 and computer==0):
        print("you lose")
    elif(you==1 and computer ==0):
        print("you win")
    elif(you==0 and computer==1):
        print("you lose")
    else:
        print("something went wrong")