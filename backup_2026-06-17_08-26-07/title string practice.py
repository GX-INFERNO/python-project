def tcs(t):
    r=t.title()
    print(r)
ui=input("ENTER")
ts=0
for i in ui:
    if(i.isspace()):
        ts+=1
if(ui.istitle()):
    print("ALREADY DONE")
elif(ts>0):
    tcs(ui)
else:
    print("SINGLE WORD")
    
