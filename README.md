# IPv4 subnet calculator 

Run with
`python3 main.py`



## COMMANDS

- menu (shows the available commands)
- convert (asks for an address and converts it)
- exit (closes the program)

Adding  -h after a command to see how to use it  (\<command> -h).


## FUNCTIONS

### Program
- IdentifyCommand (finds the command and checks for -h)
- ExecuteCommand (runs the right command)

### Commands
- Exit (stops the main loop)
- Menu (prints the commands)
- Convert (asks for the address and prints the result)

### Utilities
- ConvertBinaryToDecimal (turns a binary number into decimal)
- ConvertDecimalToBinary (turns a decimal number into binary)
- ConvertAddress (converts a whole address)



## LAYOUT (for devs)

- The user always types after "> "
- Leave an empty line after every input and at the end of every command
- Titles like "Enter \<label>:" go on their own line, with the value under them
- Errors show the wrong value in brackets: (\<value>) is not a valid!


