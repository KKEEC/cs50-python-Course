# Ask user a name and print their name
#print fucntion adds a new line at the end


name = input("What's your name? ")
# comma, automatically adds space
#default separator parameter has space in print documentation
print("Hello,", name)

print("Hello,", name, sep = "")

#plus doesnot add space and prints as it is and just concatenates the strings
print("Hello," + name)

# PRINT DOCUMENTATION TAKES 2ND PARARMETER named end="\n", if we change that print doesnot print a new line at end
print("Hello, ", end="")
print(name)

# new feature of python to format the string
# to use this feature we have to add f in the beginning of print founction so that it recognises it as formatted string

print(f"hello, {name}")

########################
#string methods
#######################

#
#strip()  removes whitespace from the start  and end of the string
name = name.strip()

print("Hello,", name)

##
# capitalisze() capitalises the first letter of the string

name = name.capitalize()

print("Hello,", name)

###
# title()  capitalises every word in a string

name = name.strip().title()

print("Hello,", name)

## string methods can already be implemented in input for example
name = input("What's Your name now?").strip().title()

print("Hello,", name)


##split()  split words into multiple single string

first, last = name.split(" ")

print("Hello,", first)
print("Hello,", last)