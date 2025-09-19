import Decode # import decoder file
import Execute as Exe # import execute file and call it Exe
import assembler as asse # import assembler file and call it asse
import signedBin as sB # import signedBin filed as sB (used for conversions)

# Create class to contain our regularly mutated components
# memory and registers are represented with lists, everything else with strings
class VirtualMachine:
    def __init__(self):
        self.instructionPointer = "0000000000000000"
        self.instructionRegister = "0000000000000000"
        self.NZPRegister = "000"
    memory = []
    registers = []

m = VirtualMachine() # create an instance of the class we created titled virtual machine

# when booting (running the program) we initialize the memory and the registers
# all addresses are initially set to 0
for i in range(0,2**16):
    m.memory.append("0000000000000000")
for i in range(0, 8):
    m.registers.append("0000000000000000")

# Function dictionary of  commands
# Functions execution is taken care of in "Execute.py"
commDict = {
    "ADD0": Exe.ADD,
    "ADD1": Exe.ADD,
    "AND0": Exe.AND,
    "AND1": Exe.AND,
    "NOT": Exe.NOT,
    "LD": Exe.LD,
    "LDI": Exe.LDI,
    "LDR": Exe.LDR,
    "ST": Exe.ST,
    "STI": Exe.STI,
    "STR": Exe.STR,
    "GET": Exe.GET,
    "GETC": Exe.GETC,
    "PUT": Exe.PUT,
    "PUTC": Exe.PUTC,
    "BR": Exe.BR,
    "JMP": Exe.JMP_JSR,
    "JSR": Exe.JMP_JSR,
    "JMPR": Exe.JMPR_JSRR,
    "JSRR": Exe.JMPR_JSRR,
    "RET": Exe.RET
}

# function loads a file into memory and sets the instruction pointer to the starting address specified
def LOAD(prompt, m):
    loadIn = prompt.split(" ")
    fname = loadIn[1]
    m.instructionPointer = loadIn[2]
    file = open(fname)
    address = int(m.instructionPointer,2)
    for line in file:
        m.memory[address] = line
        address += 1
    file.close()

# function prints 512 address (the 512 on the same page as the instruction pointer)
# indexes are represented in hexadecimal
# 16 bit string is split into four pieces
def DUMP(m):
    page = m.instructionPointer[0:8]
    startAddress = 512*int(int(page, 2)/2)
    print("\n")
    for k in range(startAddress, startAddress + 512):
        print(hex(k)[1:] + ": " + m.memory[k][0:4] + " " + m.memory[k][4:8] + " " + m.memory[k][8:12] + " " + m.memory[k][12:])
    print("\n")
# function prints the registers
# 16 bit string is split into four pieces
def REGISTERS(m):
    print("\n")
    for j in range(len(m.registers)):
        print(m.registers[j][0:4] + " " + m.registers[j][4:8] + " " + m.registers[j][8:12] + " " + m.registers[j][12:])
    print("\n")
# clears the memory by setting all the addresses to zer0
def CLEAR(m):
    for i in range(0, 2 ** 16):
        m.memory.append("0000000000000000")

# initiate the loop cycle that simulates the "ON" state
while True:
    prompt = input() # prompt for input
    #########################
    # The following if statements executes user specified functions
    if prompt[0:4] == "LOAD":
        LOAD(prompt, m) # see line 24
    elif prompt[0:8] == "ASSEMBLE":
        asse.assemble(m, prompt[9:]) # see file "assembler.py"
    elif prompt[0:4] == "DUMP":
        DUMP(m) # see line 35
        print(m.instructionPointer)
    elif prompt[0:9] == "REGISTERS":
        REGISTERS(m) # see line 45
    elif prompt[0:5] == "CLEAR":
        CLEAR(m) # see line 52
    elif prompt[0:5] == "STATE":
        # STATE prints out the contents of the machine so you can see whats going on
        DUMP(m)
        REGISTERS(m)
        print("NZP: " + m.NZPRegister)
        print("InstrPoint: " + m.instructionPointer)
        print("InstrReg " + m.instructionRegister)
    elif prompt[0:3] == "RUN":
        # when the user inputs RUN, we enter another while loop that executes the file loaded into memory
        while(True):
            # in the following 3 lines of code, we get the first instruction based on the instruction pointer
            # we then get the instruction from memory and decode it, using our decoder (code in decode.py)
            # we then increment the instruction pointer
            m.instructionRegister = m.memory[int(m.instructionPointer,2)]
            instruction = Decode.decode(m.instructionRegister)
            m.instructionPointer = sB.signedBin(int(m.instructionPointer,2) + 1, 16)
            command = instruction.split()
            #print(instruction) # testing command
            #print(command[0]) # testing command
            ###################################
            # these if statements execute the instruction specified by the decoder
            # we use the first part of the instruction to determine which instruction to call from our execute file
            if instruction[0:4] == "HALT": # if the instruction is halt, stop running
                break
            commDict[command[0]](m, instruction)  # otherwise we use the command dictionary to execute the instruction. (machine class and instruction gets passed to each function in execute file)
            #REGISTERS(m) # testing command
