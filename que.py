import Queue
def dq(q):
    print(q)
    while not q.empty():
        elt=q.get()
        print(elt)
        print(elt,q.size())
q=Queue.Queue()
q.put(10)
q.put(20)
q.put(30)
print(q.size())
dq(q)
        
