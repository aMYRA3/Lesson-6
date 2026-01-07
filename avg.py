cyclist_1 = int(input("enter a value: "))
cyclist_2 = int(input("enter value 2: "))
cyclist_3 = int(input("enter value 3: "))

avg = (cyclist_1 + cyclist_2 + cyclist_3) / 3
print ("avg =", avg)

if avg > cyclist_1 and avg > cyclist_2 and avg > cyclist_3:
    print("%d is higher than %d, %d, %d" %(avg, cyclist_1, cyclist_2, cyclist_3))
elif avg > cyclist_1 and avg > cyclist_2:
    print("%d is higher than %d, %d" %(avg, cyclist_1, cyclist_2))
elif avg > cyclist_1 and avg > cyclist_3:
    print("%d is higher than %d, %d" %(avg, cyclist_1, cyclist_3))
elif avg > cyclist_2 and avg > cyclist_3:
    print("%d is higher than %d, %d" %(avg, cyclist_2, cyclist_3))
elif avg > cyclist_1:
    print("%d is just higher than %d" %(avg, cyclist_1))
elif avg > cyclist_2:
    print("%d is just higher than %d" %(avg, cyclist_2))
elif avg > cyclist_3:
    print("%d is just higher than %d" %(avg, cyclist_3))
else:
    print("invalid input")