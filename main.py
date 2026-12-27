#variable to control program loop
running = True

#exit function to set running to false and exit the program
def Exit():
    global running #identify var as global to not create a local var
    running = False

#menu function to display available commands
def Menu():
    print("Available commands:")
    print("0. <command> -h - Show help for a specific command")
    print("1. menu - Show the command menu")
    print("2. exit - Exit program")
    print("3. convert - Converts IP between decimal and binary\n")


#converts binary numbers to decimal, starting from highest power
def ConvertBinaryToDecimal(binary):
    power = len(binary)-1
    decimal = 0
    for i in binary:
        if i == "1":
            decimal += 2**power
        elif i != "0":
            print(f"({i}) is not binary!")
            return False
        power -= 1
    return decimal

#converts decimal to binary by dividing by 2
def ConvertDecimalToBinary(decimal):
    try:
        decimal = int(decimal)
        binary = ""
        while decimal > 0:
            binary = str(decimal % 2) + binary
            decimal = decimal // 2
        return binary
    except:
        print(f"({decimal}) is not a number!")
        return False

#convert address function takes a str of an address in binary or decimal, and converts it to the other, returns False or str
def ConvertAddress(address):
    octates = address.strip().split(".")
    if len(octates) != 4:
        print(f"({len(octates)}) is not a valid number of octates for IPv4!")
        return False
    else:
        octateLength = len(octates[0])
        convertedOctates = []

        #checks if decimal value is calid for octate, int or str
        def ValidateConvertedValueForOctate(decimal):
            if decimal == False:
                return False
            try:
                decimal = int(decimal)
                if(decimal >= 0 and decimal < 256):
                    return True
                else:
                    return False
            except:
                return False
                

        for octate in octates:
            
            isValid = False
            convertedOctate = ""
            if(octateLength==8): #binary octates always 8 digits
                convertedOctate = str(ConvertBinaryToDecimal(octate))
                isValid = ValidateConvertedValueForOctate(convertedOctate)
            else: #decimal octates are 0-3 digits, any more will make ValidateConvertedValueForOctate return False
                isValid = ValidateConvertedValueForOctate(octate)
                convertedOctate = ConvertDecimalToBinary(octate)

                if isValid:
                    #values smaller than 128 have missing 0's in binary (they need to be 8 digits long, with 0's at the top) 
                    for i in range(8-len(convertedOctate)):
                        convertedOctate = "0" + convertedOctate

            if isValid:
                convertedOctates.append(convertedOctate)
            else:
                print(f"({octate}) is not a valid octate value!")
                return False

    #join converted octates in array with "."
    return ".".join(convertedOctates)

#convert function to convert IP between decimal and binary
def Convert(commandHelp=False):
    if commandHelp:
        print("Usage:\n> convert\n")
        print("Enter address:\n> <address>")
        print("         \\_ 'Address can be either decimal or binary, convert auto-detects'\n")
        return

    userAddress = input("Enter address:\n> ")
    print()
    convertedAddress = (ConvertAddress(userAddress))
    if convertedAddress:
        print(f"Converted address:\n{convertedAddress}\n")
    else:
        print(f"Address ({userAddress}) is invalid!\n")

#identifyCommand function to identify the command entered and return the command and if help was requested via help flag
def IdentifyCommand(userInput):
    userInput = userInput.strip().lower() #strip spaces and convert the userinput to lowercase 
    if userInput == "":  #if userInput is empty, return None (no command) and False (no help flag)
        return None, False
    command = userInput.split()[0]
    commandHelp = False
    if len(userInput.split()) > 1 and userInput.split()[1] == "-h": #check 2nd part for help flag
        commandHelp = True
    return command, commandHelp

#executeCommand function to execute the command entered by the user
def ExecuteCommand(command, commandHelp):
    commandsWithHelpFlag = ["convert"]
    if command not in commandsWithHelpFlag and commandHelp:
        print("No help menu for this command\n")
        return

    if command is None:
        print("No command entered. Type 'menu' to see available commands.\n")
    elif command == "menu":
        Menu()
    elif command == "exit":
        Exit()
    elif command == "convert":
        Convert(commandHelp)
    else:
        print(f"Unknown command: {command}. Type 'menu' to see available commands.\n")


#main loop
print("Enter 'menu' to see available commands.\nEnter 'exit' to quit.\n")
while running:
    userInput = input("> ")
    print()
    command, commandHelp = IdentifyCommand(userInput)
    ExecuteCommand(command, commandHelp)
