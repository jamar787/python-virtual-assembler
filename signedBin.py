# function to convert a number to an N bit binary string. 
# Helper function meant only for positive numbers/unsigned binary. 
# It has the ability to do negatives... kinda but Im just leaving it because it works and I dont wanna look at it anymore
def binNbits(num, bits):
    binv1 = bin(num) # convert num to binary 
    if num < 0:  # If its negative we take off "-0b", if its positive we take off "0b" then we add 0s to fill up misssing space if there is any
        numadd = bits - len(binv1[3:])
        binar = binv1[:3] + '0' * numadd + binv1[3:]
    else:
        numadd = bits - len(binv1[2:])
        binar = binv1[:2] + '0' * numadd + binv1[2:]
# Overflow error
    if numadd < 0:
        raise ValueError("Overflow")
    return binar # returns the binary value (no "-0b or 0b")

# Function to convert a number to signed binary
def signedBin(num, bits):
    if num < 0: # If the number is negative, we turn it into its twos complement
        binNum = [] # list to store num 
        numZero = bits - len(bin(num)[3:]) # the number of extra zeros (to create initial unsigned binary number)
        for i in range(numZero): # append all the zeros to the list 
            binNum.append("0")
        for bit in bin(num)[3:]: # append the actual number to the list 
            binNum.append(bit)
        first1 = False # bool to break the while loop when we have found the first 1 when reading from right to left
        noChange = [] # list of bits that will not be flipped (all bits including the first one to the right of the first one)
        ind = bits-1 # counter (we start from the highest index since we know the string is only going to be 16 bits)
        while(first1 == False): # as long as we haven't found the first one keep looping
            noChange.append(binNum[ind])  # Add the 'safe' item to the no change list
            if binNum[ind] == "1": # Once we have found the one do this
                first1 = True # Set first = to True and break the loop
            binNum.pop()  # pop the item
            ind -= 1 # decrement the ind counter 
        noChange.reverse() # reverse the no change string because they are currently backwards 
        for k in range(len(binNum)): # For loop to flip the rest of the bits 
            if binNum[k] == "1":
                binNum[k] = "0"
            else:
                binNum[k] = "1"
        for l in range(len(noChange)): # for loop to append the unchanged bits to the binNum
            binNum.append(noChange[l])

        convNum = ''.join(binNum) # join the now converted binNum into a string to be returned

    elif num >= 0: # If its positive we call binNbits 
        convNum = binNbits(num, bits)[2:] #convert number to binary and exclude "0b"
    return convNum # return the signed binary number 

# function to convert a 16 bit binary string to a signed integer
def signedInt(bitPatt): 
    if bitPatt[0] == "1": # if the number is negative
######## SAME AS SIGNED BIN ###########################################################
        binNum = [] # create list for binary number 
        for i in range(len(bitPatt)): # copy the string into the list 
            binNum.append(bitPatt[i])
        first1 = False 
        noChange = []
        ind = 15
        while (first1 == False):
            noChange.append(binNum[ind])
            if binNum[ind] == "1":
                first1 = True
            binNum.pop(ind)
            ind -= 1
        noChange.reverse()
        for k in range(len(binNum)):
            if binNum[k] == "1":
                binNum[k] = "0"
            else:
                binNum[k] = "1"


        for l in range(len(noChange)):
            binNum.append(noChange[l])

        convNum = ''.join(binNum)
######################################################################################

        return int("-0b" + convNum, 2) # Add a "-0b" to the string and convert it to an int + return it
    else:
        return int("0b" + bitPatt, 2) # Add a "0b" to the string and convert it to an int + return it 

# function to add to  16-bit signed binary string 
def BinaryAdd(bin1, bin2):
    binl1 = []
    binl2 = []

    for i in range(16): # copy the first and second binary string into lists binl1 and binl2 respectively
        binl1.append(bin1[i])
        binl2.append(bin2[i])
    binl1.reverse() # reverse it (makes it much easier to carry/sum)
    binl2.reverse() # reverse it
    result = [] # create list to store result 
    carry = '0' # initiate carry variable at 0
    for i in range(16): # for the length of the strings (16 bits) do compare the bits in each list:
        if (binl1[i] == '0') and (binl2[i] == '0'): # If both bits are zero 
            if carry == '1': # If the carry is 1 append a one and convert the carry to zero
                result.append('1')
                carry = '0'
            else: # otherwise append a zero to the result
                result.append('0')
        elif ((binl1[i] == '0') and (binl2[i] == '1')) or ((binl1[i] == '1') and (binl2[i] == '0')):
            # If one of the bits is one and the other is zero
            if carry == '1': # If the carry is one append a 0 and carry the one 
                result.append('0')
                carry = '1'
            else: # otherwise append a one and set the carry to 0 
                result.append('1')
                carry = '0'
        elif (binl1[i] == '1') and (binl2[i] == '1'):
            # If both the bits are one 
            if carry == '1': # if the carry is one append a 1 
                result.append('1') 
            else: # otherwise append a 0 
                result.append('0')
            carry = '1' # Carry the 1  either way
    if len(result) != 16:
        result.append(carry)
    result.reverse() # reverse the list (remember how we flipped it before)
# Overflow cases (raises error)
    if signedInt(bin1) > 0 and signedInt(bin2) > 0 and result[0] == "1": # If the sum of positive numbers yields a negative result, the sum has overflowed link(http://sandbox.mc.edu/~bennet/cs110/tc/orules.html)
        raise ValueError("Overflow")
    elif signedInt(bin1) < 0 and signedInt(bin2) < 0 and result[0] == "0": # if the sum of two negative numbers yields a positive result the sum has overflowed
        raise ValueError("Overflow")
    return ''.join(result) # joing the result list into a string and return it 