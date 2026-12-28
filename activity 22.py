start = float(input("started"))
end = float(input("ended"))

if start < end:
    while start <= end:
        print(start)
        start += 1

else:
    while  start >= end:
          print(start)
          
          start -= 1
