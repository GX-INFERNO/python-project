import os
from datetime import datetime

fl="reminders.txt"
def load():
    if not os.path.exists(fl):
        return []
    with open(fl, "r") as f:
        return[line.strip().split('|')for line in f.readlines()]
def save(rem):
    with open(fl, "w") as f:
        for t,d in rem:
            f.write(f"{t}|{d}")
def show(rem):
    if not rem:
        print('no reminders')
        return
    now=datetime.now()
    for i,(t,d) in enumerate(rem,1):
        dd=datetime.strptime(d, "%Y-%m-%d %H:%M")
        stat="overdue" if dd < now else "pending"
        print(f"{i}){t}-{d} {stat}")
print("welcome to Tom remind me")
print("1)add reminder")
print("2)view reminder")
print("3)delete reminder")
rem=load()
print("4)quit")
while True:
    se=int(input("which service do want?:"))
    if se==1:
        tsk=input('enter the task:')
        d=input("enter duedate:{YYYY-MM-DD HH:MM}:")
        rem.append([tsk,d])
        save(rem)
        print("added")
    elif se==2:
        show(rem)
    elif se==3:
        show(rem)
        if not rem:
            print("no task to delete")
        else:
            try:
                dl=int(input("enter the task num to delete:"))
                if 0 < dl <=len(rem):
                    rm=rem.pop(dl-1)
                    save(rem)
                    print(f"removed:{rm[0]}")
                else:
                    print("invalid number")
            except ValueError:
                print("enter a number")
    elif se==4:
        print("thank you")
        break
    else:
        print("service not available")
                
