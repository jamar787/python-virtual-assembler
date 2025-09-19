import signedBin as sB

def setNZP(m, num):
    if num < 0:
        m.NZPRegister = "100"
    elif num == 0:
        m.NZPRegister = "010"
    else:
        m.NZPRegister = "001"

def GETC(m, instruction):
    dxIn = input() # Get input char
    DR = instruction[6] # determine desination register
    m.registers[int(DR)] = sB.signedBin(ord(dxIn), 16) # store binary string of char in target register
    setNZP(m, ord(dxIn))  # set the NZP Pointer

def GET(m, instruction):
    dxIn = input() # Get input number
    DR = instruction[5] # determine destination register
    m.registers[int(DR)] = sB.signedBin(int(dxIn), 16) # Store binary string on num in target register
    setNZP(m, int(dxIn)) # Set NZP Pointer

def PUTC(m,instruction):
    SR = instruction[6] # determine register to pull string data from
    dxOut = m.registers[int(SR)] # pull the data from the register
    print(chr(sB.signedInt(dxOut))) # convert string to int then character and print it
    setNZP(m, sB.signedInt(dxOut)) # Set NZP pointer

def PUT(m, instruction):
    SR = instruction[5] # determine register to pull string data from
    dxOut = m.registers[int(SR)] # pull the data from the register
    print(sB.signedInt(dxOut)) # print the string to a signed int and print it out
    setNZP(m, sB.signedInt(dxOut)) # SetNZP

def AND(m, instruction):
    if instruction[3] == "0":
        # If indicator bit is 0, we perform a bitwise AND of our SR! and SR2
        m.registers[int(instruction[6])] = sB.signedBin(sB.signedInt(m.registers[int(instruction[9])]) & sB.signedInt(m.registers[int(instruction[12])]), 16)
    elif instruction[3] == "1":
        # otherwise if the indicator is 1, we perform a bitwise AND
        imm5 = instruction[11:16] # pull imm5 from instruction
        # Sign extend it!
        if imm5[0] == "0":
            signExt = "0" * 11 + imm5
        else:
            signExt = "1" * 11 + imm5
        SR1 = sB.signedInt(m.registers[int(instruction[9])]) # pull data from requested register + convert to a signed int
        m.registers[int(instruction[6])] = sB.signedBin(SR1 & sB.signedInt(signExt), 16) # perform bitwise and of SR1 and our SignExt and store the resulting binary in DR
    setNZP(m, sB.signedInt(m.registers[int(instruction[6])])) # Set NZP


def NOT(m, instruction):
    SR1 = int(instruction[8]) # pull data from requested register
    m.registers[int(instruction[5])] = sB.signedBin(~sB.signedInt(m.registers[SR1]), 16) # perofrm  bitwise not operation and store it in the destination register
    setNZP(m, sB.signedInt(m.registers[int(instruction[5])]))

def ADD(m, instruction):
    if instruction[3] == "0":
        # If indicator bit is 0
        SR1 = m.registers[int(instruction[9])] # get data from requested register 1
        SR2 = m.registers[int(instruction[12])] # get data from requested register 2
        m.registers[int(instruction[6])] = sB.BinaryAdd(SR1, SR2) # perofmr binary addition and store result in the destination register
    else:
        # Else If indicator bit is 1
        imm5 = instruction[11:16]  # pull imm5 from instruction
        # Sign extend it!
        if imm5[0] == "0":
            signExt = "0" * 11 + imm5
        else:
            signExt = "1" * 11 + imm5
        SR1 = m.registers[int(instruction[9])] # get data from the requested register
        m.registers[int(instruction[6])] = sB.BinaryAdd(SR1, signExt) # store result of adding Sr1 and out sign extended imm5 in the desination register
    setNZP(m, sB.signedInt(m.registers[int(instruction[6])]))

def LD(m, instruction):
    m.registers[int(instruction[4])] = m.memory[int(m.instructionPointer[:8] + instruction[7:16], 2)] # pull the data from memore at the requested address
    setNZP(m, sB.signedInt(m.registers[int(instruction[4])])) # Update NZP


def ST(m, instruction):
    ofst9 = m.instructionPointer[0:8] + instruction[7:16]  #determine the memory address
    m.memory[sB.signedInt(ofst9)] = m.registers[int(instruction[4])] # store data from requested register in memory at determined address
    setNZP(m, sB.signedInt(m.registers[int(instruction[4])]))  # Update NZP

def STI(m, instruction):
    register = int(instruction[5])  # determine register
    ofst9 = m.instructionPointer[0:7] + instruction[7:16] # determine memory addres, where needed memory address is stored
    address = m.memory[sB.signedInt(ofst9)] # determine our actual destination address in memory
    m.memory[sB.signedInt(address)] = m.registers[register] # put data from desired registed into desitnation address in memory
    setNZP(m, sB.signedInt(m.memory[sB.signedInt(address)])) # set NZP pointer

def STR(m, instruction):
    SR = int(instruction[5]) # determine SR
    baseR = int(instruction[8]) # determine baseR
    index6 = instruction[10:16]
    zeroext6 = "0" * 10 + index6 # 0-extend
    memAddress = sB.BinaryAdd(zeroext6, m.registers[baseR]) # detemine memory address by adding our zero extended index6 and our address at our baseR
    m.memory[sB.signedInt(memAddress)] = m.registers[SR] # store data in SR in memory at memory address found
    setNZP(m, sB.signedInt(m.registers[SR])) # set NZP

def LDI(m, instruction):
    register = int(instruction[5]) # determine the register
    ofst9 = m.instructionPointer[0:7] + instruction[7:16] # determine memory addres, where needed memory address is stored
    address = m.memory[sB.signedInt(ofst9)] # determine our actual destination address in memory
    m.registers[register] = m.memory[sB.signedInt(address)] # put data from memory address into desired register
    setNZP(m, sB.signedInt(m.memory[register])) # set NZP

def LDR(m, instruction):
    DR = int(instruction[5]) # determine destination register
    baseR = int(instruction[8]) # determine base register
    index6 = instruction[10:16] # pull index6 from instruction
    zeroext6 = "0" * 10 + index6 # zero extend the index6!
    memAddress = sB.BinaryAdd(zeroext6, m.registers[baseR]) # detemine memory address by adding our zero extended index6 and our address at our baseR
    m.registers[baseR] = memAddress # update the baseR with our new address
    m.registers[DR] = m.memory[sB.signedInt(memAddress)] # put data from memory address into desired register
    setNZP(m, sB.signedInt(m.registers[DR])) #  set NZP


def BR(m, instruction):
    # get NZP values from instruction
    n = int(instruction[3])
    z = int(instruction[4])
    p = int(instruction[5])
    ofst9 = m.instructionPointer[0:7] + instruction[7:16] # determine memory addres, where needed memory address is stored
    if(n and int(m.NZPRegister[0])) or (z and int(m.NZPRegister[1])) or (p and int(m.NZPRegister[2])):
        # if the n, or z, or p from instruction are equal to the ones from the NZP
        m.instructionPointer = ofst9 #then we set the instruction pointer to ofst9

def JMP_JSR(m, instruction):
    if instruction[0:3] == "JSR": # when L is 1
        # if we JSR, we store the instruction pointer in register 7 and we set instruction pointer to a new one
        m.registers[7] = m.instructionPointer
    m.instructionPointer = m.instructionPointer[0:7] + instruction[4:16]

def JMPR_JSRR(m, instruction):
    baseR = int(instruction[6]) # determine the base register
    index6 = instruction[8:16] # get the index6 from the instruction
    zeroext6 = "0" * 10 + index6 # zero extend the index6
    memAddress = sB.BinaryAdd(zeroext6, m.registers[baseR]) # Detemine the memory address by adding the extended index6 and the contents of baseR
    if instruction[0:3] == "JSRR": # when L is 1
        # If the user specified JSRR, we store the instruction pointer in register 7
        m.registers[7] = m.instructionPointer
    m.instructionPointer = memAddress # store the memory address we calculated in the instruction pointer


def RET(m, instruction):
    m.instructionPointer = m.registers[7] # set the instruction pointer to register 7
    #m.registers[7] = "0000000000000000" # could implement. I see no downside to doing it, but for the class it will not be implemented