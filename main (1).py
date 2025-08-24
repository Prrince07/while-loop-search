num = (23,24,12,31,20,41,32,59,71,68)
x = 41

i = 0

while i < len(num):
     if (num[i] == x):
         print("found at index",i)
         break
     else:
         print("finding")
     i+= 1 
print("end of loop")
 