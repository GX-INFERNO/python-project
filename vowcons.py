print ("=============================================================")
print ("           vowel and consonant counter")
print ("=============================================================")
print ("")
snt=input(" enter the sentence here:")
count=0
faa=0
spa=0
for char in snt:
    if char in 'aeiou':
        count+=1
    elif char in 'bcdfghjklmnpqrstvwxyz':
        faa+=1
    else:
        spa+=1
print ("the vowels are:",count)
print ("the consonants are:",faa)
print ("the space/num/special charecters are:",spa)
        
