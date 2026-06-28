def cts(t):
    ts=t.title()
    print(ts)
ui=input("ENTER")
ts=0
for b in ui:
    if b.isspace():
        ts+=1
if(ui.istitle()):
    print("ALREADY DONE")
elif(ts>0):
    cts(ui)
else:
    print("SINGLE WORD")
    
