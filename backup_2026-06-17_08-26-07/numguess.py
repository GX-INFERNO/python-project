print ("==============================================================================================")
print ("     NUMBER GUESSER")
print ("                                                BY: SKANDA RAO")
print ("==================================================================================================")
print ("")
import random
rd = random.randint[1, 100],
count = 1

while count > 0:
    print (" attempt number:", count)
    gs = int(input("guess the number:"))
    if gs == rd:
        print (" eureka! u got it right in ", count ,"attempts")
        break
    elif gs > rd:
        print ("your guess is too high")
        count+=1
    else:
        print (" your guess is low")
        count+=1
        
    
