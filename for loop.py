start = int(input("started"))
end = int(input("ended"))

if start < end:
    counter = 1
else:
    counter = -1
    


for num in range( start, end + counter,counter):
     print(num)
