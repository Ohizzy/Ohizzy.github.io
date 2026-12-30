# Instructions
# Given a string representing a variable name, return the variable name converted to SCREAMING_SNAKE_CASE.

# The given variable names will be written in one of the following formats:

# camelCase
# PascalCase
# snake_case
# kebab-case

# In the above formats, words are separated by an underscore (_), a hyphen (-), or a new word starts with a capital letter.

# To convert to SCREAMING_SNAKE_CASE:
# Make all letters uppercase
# Separate words with an underscore (_)

# Use_cases
# 1. to_screaming_snake_case("userEmail") should return "USER_EMAIL".
# 2. to_screaming_snake_case("UserPassword") should return "USER_PASSWORD".
# 3. to_screaming_snake_case("user_id") should return "USER_ID".
# 4. to_screaming_snake_case("user-address") should return "USER_ADDRESS".
# 5. to_screaming_snake_case("username") should return "USERNAME".
# 6. to_screaming_snake_case("my_variable_name") should return "MY_VARIABLE_NAME".

# --------------------------------------------------------------

# MY IMPLEMENTATION 
# Data Structure: String manipulation. Use the find() method to locate the position of the test case. Then perform expected result.

# My conditional checks:
    #1.) Words seperated by underscore ("_")
    #2.) Words seperated by hyphen ("-")
    #3.) New word starting with capital letter

# camelCase and PascalCase should trigger on the same event, depending if the next position in the String is an uppercase letter.

# def to_screaming_snake_case(variable_name):
#     if "_" in variable_name:
#         position = variable_name.find("_")
#         return variable_name[:position].upper() + variable_name[position:].upper()

#     elif "-" in variable_name:
#         position = variable_name.find("-")
#         new_var = variable_name.replace("-", "_")
#         return new_var[:position].upper() + new_var[position:].upper()
    
#     elif variable_name.islower():
#         return variable_name.upper()
    
#     else:
#         for index in range(len(variable_name) - 1):
#             if variable_name[index + 1].isupper():
#                 position = index + 1
#                 return variable_name[:position].upper() + "_" +  variable_name[position:].upper()
                 
# --------------------------------------------------------------

# GEMINI FEEDBACK & RECOMMENDATION 
# Feedback:
    # The current implementation has some issues that need to be addressed. There are a few bugs waiting to happen with edge cases, plus some opportunities to make the code much shorter, cleaner, and more Pythonic.

    #1. Redundant Slicing & Splitting
    # In your if "_" and elif "-" blocks, you find the position of the delimiter, slice the string around it, uppercase both halves, and glue them right back together.
        
        ## You don't need to slice at all! variable_name.upper() uppercases the entire string at once.
        
        ## For hyphens, variable_name.replace("-", "_").upper() handles everything—including multiple hyphens like "my-variable-name"—in a single line.

    # 2. Two Hidden Edge-Case Bugs
        ## Multiple capital letters (e.g., "myVariableName" or "UserFirstName"): In your else loop, you return the moment you hit the first uppercase letter. For "myVariableName", it would return "MY_VARIABLENAME" instead of "MY_VARIABLE_NAME".
        
        ## Single capitalized word (e.g., "Username"): It isn't lowercase, has no _ or -, and has no uppercase letter after index 0. Your loop finishes without returning anything, so the function outputs None.

# Recommendation(s):
## Option A (Closest to original implementation)
def to_screaming_snake_case(variable_name):
    result = ""
    for index, char in enumerate(variable_name):
        if char == "-":
            result += "_"
        elif char.isupper() and index > 0:
            result += "_" + char
        else:
            result += char.upper()
    return result

# Option B: The Pythonic / Regex One-Liner (Industry standard)
## Using Python's built-in re (regular expression) module is the most concise way to handle all four formats—even mixed ones:

import re

def to_screaming_snake_case(variable_name):
    # 1. Replace hyphens with underscores
    s = variable_name.replace("-", "_")
    # 2. Insert an underscore before any capital letter that isn't at the start
    s = re.sub(r"(?<!^)(?=[A-Z])", "_", s)
    # 3. Uppercase everything (and collapse accidental double underscores)
    return re.sub(r"_+", "_", s).upper()

# --------------------------------------------------------------

# TESTS
print(to_screaming_snake_case("userEmail"))
print(to_screaming_snake_case("UserPassword"))
print(to_screaming_snake_case("user_id"))
print(to_screaming_snake_case("user-address"))
print(to_screaming_snake_case("username"))
print(to_screaming_snake_case("my_variable_name"))