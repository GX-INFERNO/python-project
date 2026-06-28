import queue
def inpque(q):
    print("elements of q are")
    while not q.empty():
        e=q.get()
        print(e)
        print(q.qsize)
q=queue.Queue()
q.put(10)
q.put(20)
q.put(30)
print(q.qsize())
inpque(q)
        
