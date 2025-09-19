import signedBin as sB # import signedBin filed as sB (used for conversions)

######################################################################################################################
#                                       Assembler Directives
######################################################################################################################

def ORIG(m, directive, symbolTable, linCount):
    # specifies the address where this program should be loaded
    address = int('0' + directive[1], 16)
    m.instructionPointer = sB.signedBin(address, 16)

def END(m, directive, symbolTable, linCount):
    # Tells your assembler that the program is done - no additional lines should be translated
    # writes a final null character to memory
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = "0000000000000000"

def SET(m, directive, symbolTable, linCount):
    # Allows you to set aside the next memory location with a specified unsigned interger value
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = sB.signedBin(int(directive[1]), 16)

def FILL(m, directive, symbolTable, linCount):
    # Allows you to set aside the next memory location with a specified hex value
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = sB.signedBin(int('0' + directive[1], 16), 16)

def ASCII(m, directive, symbolTable, linCount):
    # Allows you to store a string in memory.
    # The length of the string determines the number of memory locations allocated
    # Note that strings are NULL terminated.
    fulStr = directive[1]
    for char in fulStr:
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = sB.signedBin(ord(char), 16)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = "0000000000000000"

######################################################################################################################
######################################################################################################################


######################################################################################################################
#                                          Conversion Functions
######################################################################################################################

#vI am only going to comment things once in this portion of the file, when it first appears

def BLOCK(m, directive, symbolTable, linCount):
    # Allows you to allocate a set number of memory locations and set their values to NULL
    numLocs = directive[1]
    for i in range(int(numLocs)):
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = "0000000000000000"

def HALT(m, directive, symbolTable, linCount):
    # Sets the location in memory of the instruction pointer (set by.ORIG otherwise 0) + the line count equal to HALT in Binary
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = "0000000000000000"

def TRAP(m, directive, symbolTable, linCount):
    # if directive[1] is in our symbol table (if theres a label)
    if directive[1] in symbolTable.keys():
        ofst12 = sB.signedBin(symbolTable[directive[1]], 12) # the ofst12 is generated from a binary conversion of the value assigned to the label
    else: # Otherwise the ofst12 is set to 0
        ofst12 = "000000000000"
    # Sets the location in memory of the instruction pointer (set by.ORIG otherwise 0) + the line count equal to our TRAP code
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = "0000" + ofst12

def GET(m, directive, symbolTable, linCount):
    opcode = "1010" # Sets the opcode
    DR = sB.signedBin((int(directive[1][1])), 3) # determines the Destination Register
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + "0" + "11111111"

def GETC(m, directive, symbolTable, linCount):
    opcode = "1010"
    DR = sB.signedBin((int(directive[1][1])), 3)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + "1" + "11111111"

def PUT(m, directive, symbolTable, linCount):
    opcode = "1011"
    SR = sB.signedBin((int(directive[1][1])), 3) # determines the register to pull data from
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + "0" + "11111111"

def PUTC(m, directive, symbolTable, linCount):
    opcode = "1011"
    SR = sB.signedBin((int(directive[1][1])), 3)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + "1" + "11111111"

def AND(m, directive, symbolTable, linCount):
    opcode = "0010"
    if directive[2][0] == "#": # if our directive 2 is a number, we know its now going to be a AND1 so we set that up
        DR = sB.signedBin(int(directive[1][1]), 3)
        imm5 = sB.signedBin(int(directive[2][1:]), 5) # determine the imm5 by converting the requested number to signed binary
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + DR + "1" + imm5
    else: # Otherwise we set up for a AND0
        DR = sB.signedBin(int(directive[1][1]), 3) # stores the result
        SR1 = sB.signedBin(int(directive[2][1]), 3) # determine the first register to AND
        SR2 = sB.signedBin(int(directive[3][1]), 3) # determine the second register to AND
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + SR1 + "000" + SR2

def NOT(m, directive, symbolTable, linCount):
    opcode = "0011"
    DR = sB.signedBin(int(directive[1][1]), 3)
    SR1 = sB.signedBin(int(directive[2][1]), 3) # register we are performing NOT operation on
    m.memory[sB.signedInt(m.instructionPointer)+linCount] = opcode + DR + SR1 + "111111"

def ADD(m, directive, symbolTable, linCount):
    #Same as AND
    opcode = "0001"
    if directive[2][0] == "#":
        DR = sB.signedBin(int(directive[1][1]), 3)
        imm5 = sB.signedBin(int(directive[2][1:]), 5)
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + DR + "1" + imm5
    else:
        DR = sB.signedBin(int(directive[1][1]), 3)
        SR1 = sB.signedBin(int(directive[2][1]), 3)
        SR2 = sB.signedBin(int(directive[3][1]), 3)
        m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + SR1 + "000" + SR2

def ST(m, directive, symbolTable, linCount):
    opcode = "0111"
    SR = sB.signedBin(int(directive[1][1]), 3)
    ofst9 = sB.signedBin(symbolTable[directive[2]], 9) # determines ofst9 by using value of label in symbol table
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + ofst9


def LD(m, directive, symbolTable, linCount):
    opcode = "0100"
    DR = sB.signedBin(int(directive[1][1]), 3)
    ofst9 = sB.signedBin(symbolTable[directive[2]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + ofst9

def STI(m, directive, symbolTable, linCount):
    opcode = "1000"
    SR = sB.signedBin(int(directive[1][1]), 3)
    ofst9 = sB.signedBin(symbolTable[directive[2]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + ofst9

def LDI(m, directive, symbolTable, linCount):
    opcode = "0101"
    DR = sB.signedBin(int(directive[1][1]), 3)
    ofst9 = sB.signedBin(symbolTable[directive[2]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + DR + ofst9

def STR(m, directive, symbolTable, linCount):
    opcode = "1001"
    SR = sB.signedBin(int(directive[1][1]), 3)
    baseR = sB.signedBin(int(directive[2][1]), 3) # baseR is determined (this is the register with an address
    index6 = sB.signedBin(symbolTable[directive[3]], 6) # determines the index6 by using the value of the label in the symbol table
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + baseR + index6

def LDR(m, directive, symbolTable, linCount):
    opcode = "0110"
    SR = sB.signedBin(int(directive[1][1]), 3)
    baseR = sB.signedBin(int(directive[2][1]), 3)
    index6 = sB.signedBin(symbolTable[directive[3]], 6)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + SR + baseR + index6

def JMP(m, directive, symbolTable, linCount):
    opcode = "1101"
    L = "0" # means we are not saving the instruction pointer in R7
    ofst9 = sB.signedBin(symbolTable[directive[1]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + L + "00" + ofst9

def JSR(m, directive, symbolTable, linCount):
    opcode = "1101"
    L = "1" # Means we are saving the instruction pointer in R7
    ofst9 = sB.signedBin(symbolTable[directive[1]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + L + "00" + ofst9

def BR(m, directive, symbolTable, linCount):
    opcode = "1100"
    N = "0" # initialize N value to 0
    Z = "0" # initialize Z value to 0
    P = "0" # initialize P value to 0
    for nzp in directive[1]: # for the number of NZP values passed in (since you pass N or NZ or ZP for examnple)

        if nzp == "N": # If the character is an N set our N value to 1
            N = "1"
        elif nzp == "Z": # If the character is an Z set our Z value to 1
            Z = "1"
        elif nzp == "P": # If the character is an P set our P value to 1
            P = "1"
    ofst9 = sB.signedBin(symbolTable[directive[2]], 9)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + N + Z + P + ofst9


def JMPR(m, directive, symbolTable, linCount):
    opcode = "1110"
    L = "0"
    baseR = directive[1]
    index6 = sB.signedBin(symbolTable[directive[2]], 6)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + L + "00" + baseR + index6

def JSRR(m, directive, symbolTable, linCount):
    opcode = "1110"
    L = "1"
    baseR = directive[1]
    index6 = sB.signedBin(symbolTable[directive[2]], 6)
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = opcode + L + "00" + baseR + index6

def RET(m, directive, symbolTable, linCount):
    m.memory[sB.signedInt(m.instructionPointer) + linCount] = "1111000000000000"

######################################################################################################################
######################################################################################################################