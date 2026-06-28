print("=============================================================")
print("             WORD FREQUENCIER 2.0")
print("=============================================================")
print("")
sen=input(" enter the sentence here:")
sen=sen.replace('.',' ').replace(',',' ').replace('!',' ').replace('?',' ')
wrd=sen.split()
freq={}
for i in wrd:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
sw=sorted(freq.items(), key=lambda x: x[1], reverse=True)
print("word frequency:")
for w,c in sw:
    print(f"{w}:{c}")
