print('='*20,'TODO LIST','='*20)
print("")
print("available tasks:")
print("1)show tasks")
print("2)add tasks")
print("3)delete tasks")
print("4)qiut")
import os
td="todo.txt"
def load():
    if not os.path.exists(td):
        return[]
    with open("todo.txt","r") as f:
        return[line.strip() for line in f.readlines()]
def add(tsk):
    with open("todo.txt","w") as f:
        for i in tsk:
            f.write(i +"\n")
def show(tsk):
    if not tsk:
        print("no tasks stored")
    else:
        print("your tasks:")
        for i,t in enumerate(tsk,1):
            print(f"{i}:{t}")
tsk=load()
while True:
    try:
        chs=int(input('which service u want to access?:'))
        if chs==1:
            show(tsk)
        elif chs==2:
            tk=input("enter the task to add:")
            tsk.append(tk)
            add(tsk)
            print("task added")
        elif chs==3:
            show(tsk)
            if tsk:
                
                try:
                    d=int(input("which task do you want to del?:"))
                    if 1<= d <=len(tsk):
                        rem=tsk.pop(d-1)
                        add(tsk)
                        print(f"removed:{rem}")
                    else:
                        print("invallid number")
                except ValueError:
                    print("enter numbers")
        elif chs==4:
            print("thank you")
            break
        else:
            print("service not available")
    except ValueError:
        print("enter numbers")

            
        

        
