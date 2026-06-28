#snake
def food():
    global l,s,f
    while True:
        a=random.randint(0,6)
        b=random.randint(0,6)
        f=[a,b]
        if f not in s:
            l[f[0]][f[1]]="●"         #Alt + 9679  u25CF
            break
def snake():
    global l,s,n
    print("   "*7+"SCORE =",n)
    l[s[-1][0]][s[-1][1]]="☻"        #alt+2
    for i in range(len(s)-1):
        l[s[i][0]][s[i][1]]="◘"      #alt+8
    for ch in l:
        print("   "*7+"|"+"|".join(ch)+"|")
def a():
    global s,flag1, flag2, flag3, f, l, n
    z=list(s[-1])
    z[1]=z[1]-1
    if z[1]==-1:
        flag1=True
        print("   "*7+"Game over")
    elif z in s:
        flag2=True
        print("   "*7+"Game over")
    else:
        s.append(z)
        if z==f:
            flag3=True
            n=n+1
            pass
        else:
            l[s[0][0]][s[0][1]]="_"
            s.pop(0)
        
def d():
    global s,flag1, flag2, flag3, f, l, n
    z=list(s[-1])
    z[1]=z[1]+1
    if z[1]==7:
        flag1=True
        print("   "*7+"Game over")
    elif z in s:
        flag2=True
        print("   "*7+"Game over")
    else:
        s.append(z)
        if z==f:
            flag3=True
            n=n+1
            pass
        else:
            l[s[0][0]][s[0][1]]="_"
            s.pop(0)
def w():
    global s,flag1, flag2, flag3, f, l, n
    z=list(s[-1])
    z[0]=z[0]-1
    if z[0]==-1:
        flag1=True
        print("   "*7+"Game over")
    elif z in s:
        flag2=True
        print("   "*7+"Game over")
    else:
        s.append(z)
        if z==f:
            flag3=True
            n=n+1
            pass
        else:
            l[s[0][0]][s[0][1]]="_"
            s.pop(0)
def ss():
    global s,flag1, flag2, flag3, f, l, n
    z=list(s[-1])
    z[0]=z[0]+1
    if z[0]==7:
        flag1=True
        print("   "*7+"Game over")
    elif z in s:
        flag2=True
        print("   "*7+"Game over")
    else:
        s.append(z)
        if z==f:
            flag3=True
            n=n+1
            pass
        else:
            l[s[0][0]][s[0][1]]="_"
            s.pop(0)
def viewplayer():
    import mysql.connector as ms
    cn=ms.connect(host="localhost", user="root", passwd="nigga", database="game")
    cur=cn.cursor()
    cur.execute("Show tables")
    a=cur.fetchall()
    if a==[]:
        print("   "*8+"No players registered")
    else:
        for ch in a:
            print("   "*8+ch[0])
    cn.close()
def save():
    global n
    import mysql.connector as ms
    cn=ms.connect(host="localhost", user="root", passwd="nigga", database="game")
    cur=cn.cursor()
    q=input("   "*8+"Enter name of player in lowercase")
    cur.execute("Show tables")
    a=cur.fetchall()
    flag=False
    for ch in a:
        if ch[0]==q:
            cur.execute("insert into {0} (pname, pscore) values(%s,%s)".format(q),(q,n))
            cn.commit()
            flag=True
    if flag==False:
        cur.execute("create table {0} (time datetime default now(), pname varchar(50), pscore int(4))".format(q,))
        cur.execute("insert into {0} (pname, pscore) values(%s,%s)".format(q),(q,n))
        cn.commit()
    cn.close()
def recent():
    import mysql.connector as ms
    cn=ms.connect(host="localhost", user="root", passwd="nigga", database="game")
    cur=cn.cursor()
    q=input("   "*8+"Enter name of player in lowercase")
    cur.execute("Show tables")
    a=cur.fetchall()
    flag=False
    for ch in a:
        if ch[0]==q:
            cur.execute("select * from {0}".format(q,))
            x=cur.fetchall()
            if len(x)==0:
                print("   "*8+"Player has no record")
            elif len(x)<=5:
                for c in x[::-1]:
                    print("   "*5,"Time -",c[0],"Name -",c[1],"Score -",c[2])
            else:       
                for c in x[len(x)-1:len(x)-6:-1]:
print("   "*5,"Time -",c[0],"Name -",c[1],"Score -",c[2])
            flag=True
            break
    cn.close()
    if flag==False:
        print("   "*8+"No such player")
def high():
    import mysql.connector as ms
    cn=ms.connect(host="localhost", user="root", passwd="nigga", database="game")
    cur=cn.cursor()
    cur.execute("Show tables")
    a=cur.fetchall()
    if a!=[]:
        cur.execute("create table total select * from {0}".format(a[0][0]))
    else:
        print("No records yet")
        cn.close()
        return
    if len(a)>1:
        for ch in a[1::]:
            cur.execute("insert into total select * from {0}".format(ch[0]))
    cur.execute("select * from total order by pscore")
    d=cur.fetchall()
    if len(d)<=5:
        for c in d[::-1]:
            print("   "*5,"Time -",c[0],"Name -",c[1],"Score -",c[2])
    else:
        for c in d[len(d)-1:len(d)-6:-1]:
            print("   "*5,"Time -",c[0],"Name -",c[1],"Score -",c[2])
    cur.execute("drop table total")
    cn.close()
def delete():
    import mysql.connector as ms
    cn=ms.connect(host="localhost", user="root", passwd="nigga", database="game")
    cur=cn.cursor()
    q=input("   "*8+"Enter name of player in lowercase")
    cur.execute("Show tables")
    a=cur.fetchall()
    flag=False
    for ch in a:
        if ch[0]==q:
            flag=True
            break
    if flag==False:
        print("   "*8+"No such player")
    else:
        cur.execute("select * from {0}".format(q,))
        r=cur.fetchall()
        if r!=[]:
            cur.execute("Delete from {0} where time=%s".format(q,),(r[-1][0],))
            cn.commit()
            print("   "*8+"Record deleted")
        else:
            print("   "*8+"Player has no record")
    cn.close()
print("   "*7+"Welcome to the legendary Snake game")           
while True:
    print("   "*9+"Enter your choice:")
    print("   "*8+"1-Start new game")
    print("   "*8+"2-View all players")
    print("   "*8+"3-Save game")
    print("   "*8+"4-View Recent History of player")
    print("   "*8+"5-View Top 5 highscores")
    print("   "*8+"6-Delete last record")
    print("   "*8+"7-exit")
    y= int(input("   "*8+"Enter choice"))
    if y==1:
        n=0
        l=[]
        flag1=False
        flag2=False
        flag3=False
        import random
        for j in range(7):
            l1=["_","_","_","_","_","_","_"]
            l.append(l1)
        s=[[0,0],]
        food()
        snake()
        while True:
            if flag1==True:
                print("   "*7+"Touch the wall")
                break
            elif flag2==True:
                print("   "*7+"Self collide")
                break
            elif flag3==True:
                food()
                flag3=False
            else:
                k=input("   "*7+"Enter WASD to move and E to quit")
                if k =="":
                    pass
                elif k in "Aa":
                    a()
                    snake()
                elif k in "Dd":
                    d()
                    snake()
                elif k in "Ss":
                    ss()
                    snake()
                elif k in "Ww":
                    w()
                    snake()
                elif k in "Ee":
                    break
                else:
                    pass
    elif y==2:
        viewplayer()
    elif y==3:
        save()
    elif y==4:
        recent()
    elif y==5:
        high()
    elif y==6:
        delete()
    elif y==7:
        print("   "*8+"Thanks for playing")
        break
    else:
        print("   "*8+"Invalid choice")
