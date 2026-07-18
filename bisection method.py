def square_root_bisection(num, tolerance= 0.01, maximum= 10):
    if num < 0:
        raise ValueError ("Square root of negative number is not defined in real numbers")
    elif num == 0 or num == 1:
        print (f"The square root of {num} is {num}")
        return num
    elif num != 1 and num > 0:
        low = 0
        if num < 1:
            high = 1
        else:
            high = num
        count = 0
        while count != maximum:
            count +=1
            mid = (high+low)/2
            if (high - low) <= tolerance:
                print(f"The square root of {num} is approximately {mid}")
                return mid
            elif mid*mid < num:
                low = mid
            else:
                high = mid      
        else: 
            print(f"Failed to converge within {maximum} iterations")
            return None
square_root_bisection(0.001, 1e-7, 50)
square_root_bisection(225, 1e-7, 10)
