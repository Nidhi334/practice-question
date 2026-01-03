# Read the starting and ending values from the user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

print("Prime numbers between", start, "and", end, "are:")

# Loop through each number in the given range
for num in range(start, end + 1):
    
    # Prime numbers are greater than 1
    if num > 1:
        
        # Check if num is divisible by any number other than 1 and itself
        for i in range(2, num):
            if num % i == 0:
                break
        
        # If loop completes without break, number is prime
        else:
            print(num)
