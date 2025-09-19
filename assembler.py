import directives as dirt #import assembler directives as dirt


def assemble(m, fname):
    # Function dictionary for assembler directives
    # Code can be found in the file "directives.py"
    directdict = {
        ".ORIG": dirt.ORIG,
        ".END": dirt.END,
        ".SET": dirt.SET,
        ".FILL": dirt.FILL,
        ".ASCII": dirt.ASCII,
        ".BLOCK": dirt.BLOCK,
    }
    # Function dictionary for conversion Functions
    # Code can be found in the file "directives.py"
    comdict = {
        "HALT": dirt.HALT,
        "TRAP": dirt.TRAP,
        "ADD": dirt.ADD,
        "AND": dirt.AND,
        "NOT": dirt.NOT,
        "LD": dirt.LD,
        "LDI": dirt.LDI,
        "LDR": dirt.LDR,
        "ST": dirt.ST,
        "STI": dirt.STI,
        "STR": dirt.STR,
        "GET": dirt.GET,
        "GETC": dirt.GETC,
        "PUT": dirt.PUT,
        "PUTC": dirt.PUTC,
        "BR": dirt.BR,
        "JMP": dirt.JMP,
        "JSR": dirt.JSR,
        "JMPR": dirt.JMPR,
        "JSRR": dirt.JSRR,
        "RET": dirt.RET
    }

    assFID = open(fname.strip()) #Open the assembly code file
    symbolTable = {} # create symbol table dictionary
    lines = [] # create list to hold our input lines from file
    linecount = 0 #line count so we know how many lines there are/what line we are at
    for line in assFID: # for line in file
        if line[0] != ";": # if the line is NOT a comment do stuff to it (we ignore comments)
            command = line.rstrip('\n').split( sep= '\\t') #create command by stripping new lines and splitting by tabs
            lines.append(command) #append the commnad to our list of lines.
            if command[0] != " ": # if there IS a label then do stuff
                symbolTable[command[0]] = linecount # assign the current line count to the value for our symbol dictionary
            command.remove(command[0]) # remove the label
            if command[0] != ".ORIG":
                linecount += 1 #increment the line count
    assFID.close() #close the file
    linCount = 0
    for lin in lines:
        if lin[0][0] == ".":
            directdict[lin[0]](m, lin, symbolTable, linCount) #call the appropriate assembler directive using our function dictionary
            if lin[0] == ".SET" or lin[0] == ".FILL": # if the directive is .SET or .FILL we need to increment the line count by one
                linCount += 1 #increment the line count
            elif lin[0] == ".ASCII" or lin[0] == ".BLOCK": # if the directive is ASCII or BLOCK, we need to increment the line count by the amount of lines specifed in the directive
                for i in range(int(lin[1])):
                    linCount += 1 #increment the line count
        else: # if the command is not an assembler directive call the appropriate command to be translated and increment the line count
            comdict[lin[0]](m, lin, symbolTable, linCount)
            linCount += 1