# Function to check whether all characters in a string are unique
def uniquechars(s):
    # Initialise an empty string to store unique characters
    chars=""
    # Iterate through each character in the given string
    for i in s:
       # Check whether the character is not already present in chars
        if i not in chars:
            # Add the character to chars if it is unique
            chars += i

        else:
            # Return False if a duplicate character is found
            return False
            break
            # Return True if all characters are unique
    return True

s = input("Enter a string: ")
print(uniquechars(s))

while (input("Do you want to try with another string:y/n?  ")) == "y":
    s = input("Enter a string: ")
    # Check and display whether the characters are unique
    print(uniquechars(s))


