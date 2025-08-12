#Task 1 : check given number is even or odd

n=int(input("Enter a number: "))
if n%2==0:
    print(n,"is an even number.")
else:
    print(n,"is a odd number.")


#Task 2 : sum of integer from 1 to 50 using loop

s=0
for x in range(1,51):
    s=s+x
print("Sum of numbers from 1 to 50 is:",s)
