import os

def que():
    with open("qf.txt", "w") as f:
        f.write("What is the capital of France?|Paris|London|Berlin|Madrid|1 \n")
        f.write("What is 2 + 2?|3|4|5|6|2 \n")
        f.write("What is the largest planet?|Earth|Mars|Jupiter|Saturn|3 \n")
        f.write("Which language is used for web development?|Python|Java|JavaScript|C++|3 \n")
        f.write("What is the chemical symbol for water?|H2O|CO2|NaCl|HCl|1 \n")
        print(" que file created")
def load():
    if not os.path.exists("qf.txt"):
        que()
    q=[]
    with open("qf.txt","r") as f:
        for ln in f:
            parts=ln.strip().split("|")
            q.append({
                "question": parts[0],
                "options": parts[1:5],
                "answer": int(parts[5])})
    return q
def play(q):
    sc=0
    for i,qu in enumerate(q,1):
        print(f"\n{i}) {qu['question']}")
        for j,op in enumerate(qu['options'],1):
            print(f"{j}) {op}")
        try:
            ch=int(input("enter the ans(1-4):"))
            if ch==qu['answer']:
                print("correct")
                sc+=4
            else:
                print(f"correct ans was:{qu['answer']}")
                sc=sc-1
        except ValueError:
            print("invalid input ,skipped")
    return sc
print("="*20," QUIZ WALA","="*20)
questions=load()
if not questions:
    print("quiz postponed")
    exit()
scr=play(questions)
print("="*20," RESULTS","="*20)
print(f" you scored {scr} marks")
ms=len(questions)*4
perc=(scr/ms)*100
if perc > 80:
    print("grade A")
elif perc > 60:
    print("grade B")
elif perc > 50:
    print("grade C")
elif perc > 30:
    print("grade D")
else:
    print("grade E")
