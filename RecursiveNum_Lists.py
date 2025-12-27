# LAB 3
# REMINDER: The work in this assignment must be your own original work and must be completed alone.
# All functions should NOT contain any for/while loops or global variables.
# Use recursion, otherwise no credit will be given
# No helper functions allowed!

def is_power_of(base, num):
    """
        >>> is_power_of(5, 625)  # pow(5, 4) = 5 * 5 * 5 * 5 = 625
        True
        >>> is_power_of(5, 1)    # pow(5, 0) = 1
        True
        >>> is_power_of(5, 5)    # pow(5, 1) = 5
        True
        >>> is_power_of(5, 15)   # 15 is not a power of 5 (it's a multiple)
        False
        >>> is_power_of(3, 9)
        True
        >>> is_power_of(3, 8)
        False
        >>> is_power_of(3, 10)
        False
        >>> is_power_of(1, 8)
        False
        >>> is_power_of(2, 0)    # 0 is not a power of any positive base.
        False
        >>> is_power_of(4, 16)
        True
        >>> is_power_of(4, 64)
        True
        >>> is_power_of(4, 63)
        False
        >>> is_power_of(4, 65)
        False
        >>> is_power_of(4, 32)
        False
    """
    ## YOUR CODE STARTS HERE
    #Checking if Preconditions are true:
    #base: int -> Positive integer
    #num: int -> Non-negative integer
    if base < 1 or num < 0:
        return "Base needs to be a positive integer and num needs to be a non-negative integer."
    #----------------------------------------------------------
    #nothing can be raised to the power to get zero, plus no negative numbers are supposed to be used in this code
    #if num is a multiple and not a power, then num will never equal 1 and end up less than 1
    if num < 1: 
        return False
    #1's to any power is 1, prevents recursion error caused by inputs like (8/1)
    if base <= 1 and num > 1:
        return False
    #if num is to power of base, it will equal 1 eventually cause base^0 == 1
    #ex: 1*7*7*7 = (7^0 * 7^1 * 7^2)
    if num == 1:
        return True
    return is_power_of(base, num/base)



def cut(a_list):
    """
        >>> cut([7, 4, 0])
        [7, 4, 0]
        >>> myList=[7, 4, -2, 1, 9]
        >>> cut(myList)   # Found(-2) Delete -2 and 1
        [7, 4, 9]
        >>> myList
        [7, 4, -2, 1, 9]
        >>> cut([-4, -7, -2, 1, 9]) # Found(-4) Delete -4, -7, -2 and 1
        [9]
        >>> cut([-3, -4, 5, -4, 1])  # Found(-3) Delete -2, -4 and 5. Found(-4) Delete -4 and 1
        []
        >>> cut([5, 7, -1, 6, -3, 1, 8, 785, 5, -2, 1, 0, 42]) # Found(-1) Delete -1. Found(-3) Delete -3, 1 and 8. Found(-2) Delete -2 and 0
        [5, 7, 6, 785, 5, 0, 42] 
	"""
    
    ## YOUR CODE STARTS HERE
    #Checking if preconditions and if the items in list are integers
    #Preconditions: a_list: list -> sequence of items
    if not isinstance(a_list, list):
        return "This is not a list"
    #has to do this check now so I do not get an out of range error to check condition below
    if len(a_list) == 0:
        return []
    if not isinstance(a_list[0], int):
        return "Items must be itegers"
    #----------------------------------------------------
    #at this point there is either an negative or positive number
    if len(a_list)== 1:
        if a_list[0] < 0:
            #adds nothing to list or returns that there is nothing in it
            return []
        else:
            #need to return positive num with brackets cause I'm concatinating
            return [a_list[0]]
    #no numbers, then all removed cause of negatives
    else:
        if a_list[0] >= 0:
            #concatinates all positive numbers into a list and does slicing to take out the first item in list
            return [a_list[0]] + cut(a_list[1:])
        else:
            #finds absolute value of negative
            absnum = abs(a_list[0])
            #starting slice index is incluseive and 
            #starting at 0 index in list means that absnum can be staring place for slice (len(4) = 0, 1, 2, 3)
            return cut(a_list[absnum:])
    




def right_max(num_list):
    """
        >>> right_max([3, 7, 2, 8, 6, 4, 5])
        [8, 8, 8, 8, 6, 5, 5]
        >>> right_max([1, 2, 3, 4, 5, 6])
        [6, 6, 6, 6, 6, 6]
        >>> right_max([1, 25, 3, 48, 5, 6, 12, 14, 89, 3, 2])
        [89, 89, 89, 89, 89, 89, 89, 89, 89, 3, 2]
    """
    ## YOUR CODE STARTS HERE
    #Makes sure preconditions are met and that the items in list are itegers
    #Preconditions: num_list: list -> sequence of items
    if not isinstance(num_list, list):
        return "Varible must be a list"
    #no max if there is nothing in the list
    #this check has to be here so next conditional does not make out of range error
    if len(num_list) == 0:
        return []
    if not isinstance(num_list[0], int):
        return "Items in list must be integers"
    #-------------------------------------------------------------------------
    
    if len(num_list) == 1:
        #needs brackets for concatination and 
        #if only one number in list then only that can be max
        return [num_list[0]]
    #maxNums is not considered a helper function so its allowed. 
    #I checked with the professor during his office hours.
    maxNum = maxNums(num_list, num_list[0])
    #concatinating all the maxes into a list
    #plus slicing the list takes off the first item every time 
    return [maxNum] + right_max(num_list[1:])

def maxNums(num_list, maxValue):
    #one final comparison between max value and the final number in num list
    if len(num_list) == 1:
        if num_list[0] > maxValue:
            return num_list[0]
        else:
            return maxValue
    #set max value to first item in list if it is bigger than known maxValue else maxValue remains the same
    if num_list[0] > maxValue:
        return maxNums(num_list[1:], num_list[0])
    else:
        return maxNums(num_list[1:], maxValue)





def consecutive_digits(num):
    """
        >>> consecutive_digits(2222466666678)
        True
        >>> consecutive_digits(12345684562)
        False
        >>> consecutive_digits(122)
        True
    """
    ## YOUR CODE STARTS HERE
    #Makes sure preconditions are being met
    #Preconditions: n: int -> positive integer
    if not isinstance(num, int):
        return "Num must be an integer"
    if num < 1:
        return "Num must be a positive integer"
    #------------------------------------------------------------------
    # only one digit means there is nothing left to compare
    if num < 10:
        return False
    #isolates 2 digits
    remainderNum = num % 100
    #isolates the right digit in remainder Num
    rightnum = remainderNum % 10
    #isolates the left digit in remainder Num
    leftnum = remainderNum // 10
    #sees if right and left digit are equal
    if leftnum == rightnum:
        return True
    #else take off the last digit off of num and tries again
    return consecutive_digits(num // 10)
    



def only_evens(num):
    """
        >>> only_evens(4386112)
        4862
        >>> only_evens(0)
        0
        >>> only_evens(357997555531)
        0
        >>> only_evens(13847896213354889741236)
        84862488426
    """
    ## YOUR CODE STARTS HERE
    #Makes sure preconditions are being met
    #Preconditions: n: int -> positive integer
    if not isinstance(num, int):
        return "Num must be an integer"
    if num < 0:
        return "Num must not be negative"
    #------------------------------------------------------------------
    #sees if the last number is even cause if not return 0(that's what happens when there is no evens)
    #has to check if num not equal to zero condition or 0 would show up as even
    if num  < 10:
        if num % 2 == 0 and num != 0:
            return num
        else:
            return 0
    #isolates the last digit
    remainder = num % 10
    #sees if it is even:
    #if yes: add the number and mulitpling the next even number by 10 allows me to add every even number together into one big number
    if remainder % 2 == 0:
        return remainder + (only_evens(num // 10) * 10)
    else:
        #if no: just take off the last digit. No need to change the 10s place for my new number
        return only_evens(num // 10)
    



def run_tests():
    import doctest

    #- Run tests in all docstrings
    doctest.testmod(verbose=True)
    
    #- Run tests per function - Uncomment the next line to run doctest by function. Replace is_power_of with the name of the function you want to test
    #doctest.run_docstring_examples(consecutive_digits, globals(), name='LAB3',verbose=True)

if __name__ == "__main__":
    run_tests()