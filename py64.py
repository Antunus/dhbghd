#Program to check if a number is power of 4

def power_of_four(n):
    
    count = 0

    #If only 1 set bit exists
    if n > 0 and (n & (n - 1)) == 0:
        while (n > 1):
            n = n >> 1
            count += 1

        #If count is even return True else False
        if count % 2 == 0:
            return True
        else:
            return False
        
        number = int(input("Enter a number: "))
        if power_of_four(number):
            print(f"{number} is a power of 4")
        else:
            print(f"{number} is not a power of 4")
    