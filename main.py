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
            print("Number is not binary!\n")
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
        print("Not a number!\n")
        return False


#convert function to convert IP between decimal and binary
def Convert(commandHelp=False):
    if commandHelp:
        print("Usage:\n>convert")
        print(">Enter address: <address>")
        print("'Address can be either decimal or binary, convert auto-detects")
        return
    address = input("Enter address: ")
    octates = address.strip().split(".")
    if len(octates) !=4:
        print("Invalid address! Insuffiecent octates")
        return
    else:
        #to check if its binary or decimal
        octateLength = len(octates[0])
        converted = ""

        if octateLength == 8:
            for octate in octates:
                decimal = ConvertBinaryToDecimal(octate)
                if decimal = False:
                    return
                if decimal > 255:
                    print("Not a valid octate value!\n")
                    return
                else converted += str(decimal) + "."

        elif octateLength <=3:
            for octate in octates:
                binary = ConvertDecimalToBinary(octate)
                if binary == False:
                    return
                if int(octate) > 255:
                    print("Not a valid octate value!\n")
                    return
                else:
                    converted += str(binary) + "."
        
        
        print(converted)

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
    if command is None:
        print("No command entered. Type 'menu' to see available commands.\n")
    elif command == "menu":
        Menu()
    elif command == "exit":
        Exit()
    else:
        print(f"Unknown command: {command}. Type 'menu' to see available commands.\n")


#main loop
print("Enter 'menu' to see available commands.\nEnter 'exit' to quit.")
# while running:
#     userInput = input("Enter command: ")
#     command, commandHelp = IdentifyCommand(userInput)
#     ExecuteCommand(command, commandHelp)

#print(ConvertBinaryToDecimal("1111a11"))
#print(ValidateOctate("7a897"))
Convert()