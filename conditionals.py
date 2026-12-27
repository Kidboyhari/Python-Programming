a = int(input("Enter your age: "))
if(a>=18):
    print("You're above the consent age")
elif(a<0):
    print("You're entering an invalid negative age")
elif(a==0):
    print("You have entered an invalid age ")
else:
    print("You're below the consent age")