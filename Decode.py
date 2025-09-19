def decode(bitPattern):
    if bitPattern[0:4] == '0000':
        opcode = "HALT" # set the opcode (I am only going to comment things once in this file, when it first appears)
        # returns HALT
        #         0:3
        return opcode
    elif bitPattern[0:4] == '0001':
        opcode = "ADD"
        DR = bitPattern[4:7] # determine the destination register
        if bitPattern[10] == "1": # if our indicator bit is 1,
            imm5 = bitPattern[11:16] # set the imm5
            SR1 = bitPattern[7:10] # set the other input
            # returns ADD1 R(DR) R(SR1) 00000
            #        0:2 3   6      9   11:
            return opcode + "1" + " R" + str(int(DR, 2)) + " R" + str(int(SR1, 2)) +  " " + str(imm5)
        else:
            SR2 = bitPattern[13:16] # get first number
            SR1 = bitPattern[7:10] # get second number
            # returns ADD0 R(DR) R(SR1) R(SR2)
            #        0:2 3    6     9      12
            return opcode + "0" + " R" + str(int(DR,2)) + " R" + str(int(SR1, 2)) + " R" + str(int(SR2, 2))
    elif bitPattern[0:4] == '0010':
        opcode = "AND"
        DR = bitPattern[4:7]
        if bitPattern[10] == "1":
            imm5 = bitPattern[11:16]
            SR1 = bitPattern[7:10]
            # returns AND1 R(DR) R(SR1) 00000
            #        0:2 3   6      9   11:
            return opcode + "1" + " R" + str(int(DR, 2)) + " R" + str(int(SR1, 2)) + " " + str(imm5)
        else:
            SR2 = bitPattern[13:16]
            SR1 = bitPattern[7:10]
            # returns AND0 R(DR) R(SR1) R(SR2)
            #        0:2 3    6     9      12
            return opcode + "0" + " R" + str(int(DR, 2)) + " R" + str(int(SR1, 2)) + " R" + str(int(SR2, 2))
    elif bitPattern[0:4] == '0011':
        opcode = "NOT"
        DR = bitPattern[4:7]
        SR1 = bitPattern[7:10]
        # returns NOT R(DR) R(SR1)
        #         0:2    5     8
        return opcode + " R" + str(int(DR,2)) + " R" + str(int(SR1, 2))
    elif bitPattern[0:4] == '0100':
        opcode = "LD"
        DR = bitPattern[4:7]
        ofst9 = bitPattern[7:16]
        # returns LD R(DR) 000000000
        #        0:1    4  6:
        return opcode + " R" + str(int(DR,2)) + " " + ofst9
    elif bitPattern[0:4] == '0101':
        opcode = "LDI"
        DR = bitPattern[4:7]
        ofst9 = bitPattern[7:16]
        # returns LDI R(DR) 000000000
        #         0:2    5  7:
        return opcode + " R" + str(int(DR, 2)) + " " + ofst9
    elif bitPattern[0:4] == '0110':
        opcode = "LDR"
        DR = bitPattern[4:7]
        baseR = bitPattern[7:10]
        index6 = bitPattern[10:16]
        # returns LDR R(DR) R(baseR) 000000
        #         0:2    5      8    10:
        return opcode + " R" + str(int(DR,2)) + " R" + str(int(baseR,2)) + " " + index6
    elif bitPattern[0:4] == '0111':
        opcode = "ST"
        SR = bitPattern[4:7]
        ofst9 = bitPattern[7:16]
        # returns ST R(DR) 000000000
        #        0:1    4  6:
        return opcode + " R" + str(int(SR,2)) + " " + ofst9
    elif bitPattern[0:4] == '1000':
        opcode = "STI"
        SR = bitPattern[4:7]
        ofst9 = bitPattern[7:16]
        # returns STI R(DR) 000000000
        #         0:2    5  7:
        return opcode + " R" + str(int(SR, 2)) + " " + ofst9
    elif bitPattern[0:4] == '1001':
        opcode = "STR"
        SR = bitPattern[4:7]
        baseR = bitPattern[7:10]
        index6 = bitPattern[10:16]
        # returns STR R(DR) R(baseR) 000000
        #         0:2    5      8    10:
        return opcode + " R" + str(int(SR, 2)) + " R" + str(int(baseR, 2)) + " " + index6
    elif bitPattern[0:4] == '1010':
        DR = bitPattern[4:7]
        if bitPattern[7] == "1":
            opcode = "GETC"
            # returns GETC R(DR)
            #         0:3     6
            return opcode + " R" + str(int(DR,2))
        elif bitPattern[7] == "0":
            opcode = "GET"
            # returns GET R(DR)
            #         0:2    5
            return opcode + " R" + str(int(DR, 2))
    elif bitPattern[0:4] == '1011':
        SR = bitPattern[4:7]
        if bitPattern[7] == "1":
            opcode = "PUTC"
            # returns PUTC R(DR)
            #         0:3     6
            return opcode + " R" + str(int(SR,2))
        elif bitPattern[7] == "0":
            opcode = "PUT"
            # returns PUT R(DR)
            #         0:2    5
            return opcode + " R" + str(int(SR, 2))
    elif bitPattern[0:4] == '1100':
        opcode = "BR"
        n = bitPattern[4]
        if n == "1":
            n = "1"
        else:
            n = "0"
        z = bitPattern[5]
        if z == "1":
            z = "1"
        else:
            z = "0"
        p = bitPattern[6]
        if p == "1":
            p = "1"
        else:
            p = "0"
        ofst9 = bitPattern[7:16]
        # returns BR nzp 000000000
        #        0:1 3:5 7:
        return opcode + " " + bitPattern[4:7] + " " + ofst9
    elif bitPattern[0:4] == '1101':
        L = bitPattern[4]
        if L == "0":
            opcode = "JMP"
        else:
            opcode = "JSR"
        ofst9 = bitPattern[7:16]
        # returns (JMP or JSR) 000000000
        #              0:2     5:
        return opcode + " " + ofst9
    elif bitPattern[0:4] == '1110':
        L = bitPattern[4]
        if L == "0":
            opcode = "JMPR"
        else:
            opcode = "JSRR"
        baseR = bitPattern[8:10]
        index6 = bitPattern[10:16]
        # returns (JMPR or JSRR) R(baseR) 000000
        #              0:3           6    8:
        return opcode + " R" + str(int(baseR,2)) + " " + index6
    elif bitPattern[0:4] == '1111':
        opcode = "RET"
        # returns RET
        #         0:2
        return opcode