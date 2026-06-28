import os
import random

fl="flascard.txt"

def load():
    if not os.path.exists(fl):
        return []
    with open(fl,"r") as f:
        return [line.strip().split("|") for line in f.readlines()]
def save(crd):
    with open(fl,"w") as f:
        for q,a in crd:
            f.write(f"{q}|{a}\n")
def show(crd):
    if not crd:
        print("flashcards not available")
        return
    for i,(q,a) in enumerate(crd,1):
        print(f"{i}){q}-------A:{a}")
def quiz(crd):
    if not crd:
        print("flashcards not available")
        return
    c=random.choice(crd)
    print(f"\n Q){c[0]}")
    ans=input("answer:")
    if ans.strip().lower()==c[1].strip().lower():
        print("correct")
    else:
        print(f"wrong, correct answer:{c[1]}")
print("="*20,"FLASHY TOM","="*20)
crd=load()
print("1)view flashcard")
print("2)add flashcard")
print("3)quiz")
print("4)quit")
while True:
    chs=int(input("choose ur service:"))
    if chs==1:
        show(crd)
    elif chs==2:
        q=input("question:")
        a=input("answer:")
        crd.append([q,a])
        save(crd)
        print("added")
    elif chs==3:
        quiz(crd)
    elif chs==4:
        print("thank you")
        exit()
    else:
        print("service not available")
        
        
            
