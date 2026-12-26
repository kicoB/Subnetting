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
while running:
    userInput = input("Enter command: ")
    command, commandHelp = IdentifyCommand(userInput)
    ExecuteCommand(command, commandHelp)