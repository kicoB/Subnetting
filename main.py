def Menu():
    print("Available commands:")
    print("0. <command> -h - Show help for a specific command")
    print("1. menu - Show the command menu")
    print("2. exit - Exit program")
    print("3. convert - Converts IP between decimal and binary")

def IdentifyCommand(userInput):
    userInput = userInput.strip().lower()
    command = userInput.split()[0]
    commandHelp = False
    if len(userInput.split()) > 1 and userInput.split()[1] == "-h":
        commandHelp = True
    return command, commandHelp


print("Enter 'menu' to see available commands.\nEnter 'exit' to quit.\n")
while True:
    userInout = input("Enter command: ")
    command, commandHelp = IdentifyCommand(userInout)
    print(f"Command: {command}, Help: {commandHelp}")