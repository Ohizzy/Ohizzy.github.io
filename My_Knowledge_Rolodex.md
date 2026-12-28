<details>
<summary><b>Python Toolkit</b></summary>

<details>
<summary>The Basics</summary>

# Useful notes
1. Dynamic Typing: Python is a dynamically typed language, meaning you don't need to declare a variable's data type. Python determines the type from the value assigned to the variable.

# Common Data types
1. type() Function: To see the type for a variable, you can use the type() function below:
```python
greeting = 'Hello there!'
age = 21

print(type(greeting)) # <class 'str'>
print(type(age)) # <class 'int'>
```

2. isinstance() is a built-in Python function that checks whether an object belongs to a specified class or data type, returning True or False. It is the standard way to validate data types and handle inheritance in Python.

```python
greeting = 'Hello world'
name = 'John Doe'

print(isinstance(greeting, str)) # True
print(isinstance(name, int)) # False

# To check against more than one type, put the types in parentheses, separated by commas, and pass them as the second argument. The result is True if the value is an instance of any listed type:

account_balance = 12
print(isinstance(account_balance, (int, float))) # True
```

# Working with Strings
1. Quotes Inside Strings: You can use the opposite quote type around a string to avoid escaping its quotation marks
```python
msg = "It's a sunny day"
quote = 'She said, "Hello!"'
```

2. Escaping Strings: You can use a backslash (\) if your string contains quotes like this
```python
msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\""
```

3. Escape Sequences: A backslash combined with another character can represent a special character. For example, \n represents a newline, \t represents a tab, and \\ represents a single backslash
```python
print('Hello\nworld')
# Hello
# world

print('Name:\tAlice')  # Name:   Alice
print('C:\\Users\\Alice')  # C:\Users\Alice
```

4. in Operator: This returns a boolean that specifies whether the character or characters exist in the string or not:
```python
my_str = 'Hello world'

print('Hello' in my_str)  # True
print('hey' in my_str)    # False
print('hi' in my_str)    # False
print('e' in my_str)  # True
print('f' in my_str)  # False
```

5. Getting the Length of a String: The len() function returns the number of characters in a string:
```python
developer = 'Jessica'

print(len(developer)) # 7
```

## String interpolation
 - The process of inserting variables and expressions into a string is called string interpolation. Python has a category of string called f-strings (short for formatted string literals), which allows you to handle interpolation with a compact and readable syntax.
 
 - F-strings start with f (either lowercase or uppercase) before the quotes, and allow you to embed variables or expressions inside replacement fields indicated by curly braces ({})
 
``` python
    name = 'John Doe'
    age = 26
    name_and_age = f'My name is {name} and I am {age} years old'
    print(name_and_age) # My name is John Doe and I am 26 years old

    num1 = 5
    num2 = 10
    print(f'The sum of {num1} and {num2} is {num1 + num2}') # The sum of 5 and 10 is 15
```

## String slicing
String slicing lets you extract a portion of a string or work with only a specific part of it.
 - Syntax: string[start:stop:step]

```python
my_str = 'Hello world'
print(my_str[0:11:2])  # Hlowrd
```

A helpful trick you can do with the step parameter is to reverse a string by setting step to -1, and leaving start and stop blank:
```python
my_str = 'Hello world'
print(my_str[::-1]) # dlrow olleH
```

## String methods
1. upper(): Returns a new string with all characters converted to uppercase.
```python
my_str = 'hello world'

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD
```

2. lower(): Returns a new string with all characters converted to lowercase.
```python
my_str = 'Hello World'

lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world
```

3. strip(): Returns a new string with the specified leading and trailing characters removed. If no argument is passed it removes leading and trailing whitespace.
```python
my_str = '  hello world  '

trimmed_my_str = my_str.strip()
print(trimmed_my_str)  # hello world
```

4. replace(old, new): Returns a new string with all occurrences of old replaced by new.
```python
my_str = 'hello world'

replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world
```

5. split(separator): Splits a string on a specified separator into a list of strings. A list groups values between square brackets. If no separator is specified, split() splits on whitespace.
```python
my_str = 'hello world'

split_words = my_str.split()
print(split_words)  # ['hello', 'world']
```

6. join(): Joins the strings in a collection into a single string with a separator.
```python
my_list = ['hello', 'world']

joined_my_str = ' '.join(my_list)
print(joined_my_str)  # hello world
```

7. startswith(prefix): Returns a boolean indicating if a string starts with the specified prefix.
```python
my_str = 'hello world'

starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)  # True
```

8. endswith(suffix): Returns a boolean indicating if a string ends with the specified suffix.
```python
my_str = 'hello world'

ends_with_world = my_str.endswith('world')
print(ends_with_world)  # True
```

9. find(substring): Returns the index of the first occurrence of substring, or -1 if it doesn't find one.
```python
my_str = 'hello world'

world_index = my_str.find('world')
print(world_index)  # 6
```

10. count(substring): Returns the number of non-overlapping occurrences of a substring in a string.
```python
my_str = 'hello world'

o_count = my_str.count('o')
print(o_count)  # 2
```

11. capitalize(): Returns a new string with the first character capitalized and the other characters lowercased.
```python
my_str = 'hello world'

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world 
```

12. isupper(): Returns True if the string contains at least one cased character and all cased characters are uppercase. Otherwise, it returns False.
```python
 my_str = 'hello world'

is_all_upper = my_str.isupper()
print(is_all_upper)  # False
```

13. islower(): Returns True if the string contains at least one cased character and all cased characters are lowercase. Otherwise, it returns False.
```python
my_str = 'hello world'

is_all_lower = my_str.islower()
print(is_all_lower)  # True 
```

14. title(): Returns a new string with the first letter of each word capitalized and the remaining letters lowercased.
```python
my_str = 'hello world'

title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World
```

## Translating Strings
1. str.maketrans(): Takes two strings of equal length and returns a translation table that maps each character of the first string to the corresponding character of the second string. Each character in the translation table is stored as a Unicode ordinal, a number that uniquely identifies the character.
``` python
lower_chars = 'abc'
upper_chars = 'ABC'

table = str.maketrans(lower_chars, upper_chars)
print(table) # {97: 65, 98: 66, 99: 67}
```

# Operators with Integers and Floats
1. Modulo Operator (%): This returns the remainder when a number is divided by another number
```python
int_1 = 56
int_2 = 12

print(int_1 % int_2) # 8
```

2. Floor Division (//): This operator is used to divide two numbers and round down the result to the nearest whole number
```python
int_1 = 56
int_2 = 12

print(int_1 // int_2) # 4
```

3. Exponentiation Operator (**): This operator is used to raise a number to the power of another
``` python
int_1 = 4
int_2 = 2

print(int_1 ** int_2) # 16
```

- Floating-Point Approximation: Some decimal fractions cannot be represented exactly in binary, so they are stored as finite approximations. This can cause small rounding errors, such as the 64.80000000000001 multiplication result above.
``` python
print(0.1 + 0.2) # 0.30000000000000004
```

4. float() Function: You can use this function to convert an integer or a valid decimal string to a float, or to create a special float value that represents positive infinity, which is greater than any finite integer or float
``` python
num = 4

print(float(num)) # 4.0
print(float('7.8')) # 7.8
print(float('inf')) # inf
```

5. int() Function: You can use this function to convert a float to an integer.
``` python
num = 4.0

print(int(num)) # 4
round() Function: With one argument, this rounds a number to the nearest whole integer. Pass a second argument to specify the number of decimal places:
num_1 = 3.4
num_2 = 7.7

print(round(num_1)) # 3
print(round(num_2)) # 8
print(round(3.14159, 2)) # 3.14
```

6. abs() Function: This is used to return the absolute value of a number
``` python
num = -13

print(abs(num)) # 13
```

7. pow() Function: This raises a number to the power of another. With integer arguments, you can pass a third, nonzero argument to calculate the result modulo that value
``` python
result = pow(2, 3)
print(result)  # 8
print(pow(2, 3, 5)) # 3
```

# Format Specifications and Formatting Numbers
1. Format Specifications: An f-string lets you control how a number looks when displayed, without changing the original value, so you can keep using it in calculations.
 - The expression f"{value:.2f}" displays value with exactly two digits after the decimal point.
 - Inside the braces, each character has a specific role:
    * The colon : introduces the format specification.
    * .2 selects two decimal places.
    * f selects fixed-point presentation, which displays the number in decimal notation.
    * round() versus f-string formatting: An expression like round(value, 2) gives you a numeric result you can use in further calculations.
 - Printing that result uses Python's usual number display, so trailing zeros are not guaranteed:

``` python
value = 12.5

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value) # 12.5
print(formatted_value) # 12.50
```

# Common Built-in Functions
1. input() Function: This is used to prompt the user for some input:
```python
name = input('What is your name?') # User types 'Kolade' and presses Enter
print('Hello', name) # Hello Kolade
```

2. int() Function: This is used to convert a number, boolean, or a string representing an integer to an integer.
```python
print(int(3.14)) # 3
print(int('42')) # 42
print(int(True)) # 1
print(int(False)) # 0
```

## Working with the bool() Function
1. bool() Function: If you want to check whether a value is truthy or falsy, you can use the built-in bool() function. It explicitly converts a value to its boolean equivalent and returns True for truthy values and False for falsy values.
``` python
print(bool(False)) # False
print(bool(0))  # False
print(bool('')) # False

print(bool(True)) # True
print(bool(1)) # True
print(bool('Hello')) # True
```

## Working with Functions
1. Functions: Functions are reusable pieces of code that run when you call them. To call a function, you need to reference the function name followed by a set of parentheses.
    - When builiding a skeleton function, use the 'pass' keyword to avoid Identation errors.
```python
# Defining a function
def test():
    pass

def get_sum(num_1, num_2):
    return num_1 + num_2

result = get_sum(3, 4) # function call
print(result) # 7
```

2. Parameters and Arguments: Parameters are the names listed in a function definition, such as num_1 and num_2 above. Arguments are the values passed when calling the function, such as 3 and 4.
If you call the function without the correct number of arguments, you will get a TypeError:

```python
def calculate_sum(a, b):
    print(a + b)

calculate_sum()

# TypeError: calculate_sum() missing 2 required positional arguments: 'a' and 'b'
```

3. Positional Arguments: These arguments are matched to parameters by their position in the function call.

``` python
def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Alice', 25)
# My name is Alice and I am 25 years old.
```

4. Keyword Arguments: These arguments use name=value to match a parameter by name. They can appear in a different order from the parameters:
```python
introduce(age=25, name='Alice')
# My name is Alice and I am 25 years old.
```

5. Combining Argument Types: Positional arguments must come before keyword arguments. Each parameter can receive only one value:
``` python
introduce('Alice', age=25)
# My name is Alice and I am 25 years old.
```

6. return Statement: A return statement ends the function and makes its value available where the function was called.

7. None: None represents the absence of a value. If a function does not explicitly return a value, then the default return value is None:
```python
def greet():
    print('hello')

result = greet() # hello
print(result) # None
```
</details>

<br>

<details>
<summary>Loops & Sequences</summary>
 
 ## Enumerate and Zip functions
 1. Enumerate(): The enumerate() function returns an enumerate object that pairs each item in an iterable with a count. By default, the count starts at 0.
    - This removes the need for manually creating and updating a count variable.
    - The enumerate() function also accepts an optional start argument that specifies the starting value for the count. If this argument is omitted, then the count will begin at 0.
 ``` python
 # Old code
languages = ['Spanish', 'English', 'Russian', 'Chinese']

count = 0

for language in languages:
    print(f'Count {count} and language {language}')
    count += 1

 # New code
languages = ['Spanish', 'English', 'Russian', 'Chinese']

for count, language in enumerate(languages):
    print(f'Count {count} and language {language}')
# Count 0 and language Spanish
# Count 1 and language English
# Count 2 and language Russian
# Count 3 and language Chinese
```

2. Zip(): Used to iterate over multiple iterables in parallel. Returns an iterator of tuples, each containing one element from each input iterable.
``` python
developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]

list(zip(developers, ids))
# [('Naomi', 1), ('Dario', 2), ('Jessica', 3), ('Tom', 4)]

for name, dev_id in zip(developers, ids):
    print(f'Name: {name}')
    print(f'ID: {dev_id}')
# Name: Naomi
# ID: 1
# Name: Dario
# ID: 2
# Name: Jessica
# ID: 3
# Name: Tom
# ID: 4
```
</details>

<br>

</details>