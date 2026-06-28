import random
print('='*20,' MONOPOLY DICE THROWER','='*20)
while True:
    
    rolls=[]
    for i in range(2):
        v=random.randint(1,6)
        rolls.append(v)
        print(f"die:{i+1}:{v}")
        
    print(f"move {sum(rolls)} plots")    
    c=input(" throw die for next person[next] or stop playing?[quit]")
    if c=='quit':
        break
    elif c!='next':
        print("could not hear it ...i assume it was next")
    else:
        print("next player on board please")
