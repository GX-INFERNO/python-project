import random
import os
print("="*20,"number guesser","="*20)
hs="high_score.txt"
def load():
    if not os.path.exists(hs):
        return None
    with open("high_score.txt","r") as f:
        return int(f.read().strip())
hc=load()
print("the highscore is:",hc)
c=1
rd=random.randint(1, 100)


while True:
    print(f"attempts:{c}")
    gs=int(input("what is ur guess?:"))
    if gs==rd:
        print(f"wow u got it right, in {c} attempts")
        break
    elif gs>rd:
        print(" your guess is high")
    else:
        print(" your guess is low")
    c+=1

def save(c):
     with open("high_score.txt","w") as f:
         f.write(str(c))
if hc is None or c<hc:
    print("you created a new highscore!")
    save(c)
else:
    print(f"the high score is still:{hc}")
    
    
