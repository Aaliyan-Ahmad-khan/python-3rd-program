
#LAB ACTIVITIES
#Lab Activity 1
x = 0 
while(x<4):
    print("The value of x is:",x) 
    x = x + 1


#Lab Activity 2    
subjects = ['Maths','English','Urdu'] 
for subject in subjects: 
    print("The name of the subject is:",subject)


#Lab Activity 3  
subjects = ['Maths','English','Urdu'] 
grades = ['A','B'] 
for subject in subjects: 
    print("The name of the subject is:",subject) 
    for grade in grades: 
        print("The name of the grade is:", grade)
        
        

#LAB TASKS
# lab task 1 
n= int(input("enter a number : "))
print("natural numbers from 1 to ",n)
for i in range(1, n+1):
    print(i, end=" ")



# lab task 2
print("even numbers between 1 and 100 are : ")
for num in range(2,101,2):
    print(num,end=" ")   
    
      

# lab task 3
while True:
    
    x =int(input("enter a number: "))
    if x<=1:
        print(f"{x} is not prime. Try again.")
        continue
    if all(x % i != 0 for i in range(2, x)):
        print(f"{x} is a prime number. code ends.")
        continue
    else:
            print(f"{x} is not prime. Try again.")


# lab task 4
print("Tables from 1 to 8:")
for x in range(1,9):
    print(f"\nTable of {x}:")
    for i in range(1, 11):
       print(f"{x} x {i} = {x * i}")
        
        
 
# Lab task 5 
n = 4
for i in range(1, n + 1):
    print(" " * (n - i) * 2, end="")
    for j in range(1, i + 1):
        print(2 ** (j - 1), end=" ")
    for j in range(i - 1, 0, -1):
     print(2 ** (j - 1), end=" ")
    print()            



