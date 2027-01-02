<details>
<summary><b>Programming Toolbox</b></summary>

<details>
<summary>1. Python Toolkit</summary>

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
</details> <!--End of Python Basics block-->

<br>

<details>
<summary>Loops & Sequences</summary>
 
 # General notes
1. An iterable is an object that can be looped over one item at a time, such as a string, list, or tuple.

2. Mutability
    - Lists are mutable, meaning you can update any element in the list as long as you pass in a valid index number. To update lists at a particular index, you can assign a new value to that index.
    - Tuples are immutable, meaning their element references cannot be replaced, added, or removed once created. If you try to update one of the items in the tuple, you will get a TypeError
        *  A tuple can contain mutable objects, such as lists. Those objects can change while the tuple continues to refer to them.
        ```python
        greetings = (['hello'],)
        original_list = greetings[0]
        greetings[0].append('hi')
        print(greetings) # (['hello', 'hi'],)
        print(greetings[0] is original_list) # True
        ```

* When to use a Tuple vs a List?: If you need a dynamic collection of elements where you can add, remove, and update elements, then you should use a list. If you need a sequence whose element references stay fixed, you can use a tuple. Any mutable objects it contains can still change.

3. Commonality between Lists and Tuples
    1. index(): Used to find the first index where an element can be found in an iterable.
        - If the element cannot be found using the index() method, then the result will be a ValueError.
        - You can pass an optional start index to the index() method to specify where to start searching for the item in the iterable.
        - You can also pass in an optional end index to the index() method to specify where to stop searching for the item in the iterable.        
    ```python
    # List usage of index 
    programming_languages = ['Rust', 'Java', 'Python', 'C++']
    programming_languages.index('Java') # 1

    # Tuple usage of index
    programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
    programming_languages.index('Python', 3) # 5 - Usage of start index.
    
    programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python', 'JavaScript', 'Python')
    programming_languages.index('Python', 2, 5) # 2 - Usage of end index.
    ```

    2. sorted(): Used to sort the elements in any iterable and return a new sorted list.
        ```python
        numbers = [19, 2, 35, 1, 67, 41]
        sorted_numbers = sorted(numbers)

        print(sorted_numbers) # [1, 2, 19, 35, 41, 67]
        print(numbers) # [19, 2, 35, 1, 67, 41]
        ```
        - Modifying Sorting Behavior: You can customize the sorting behavior for an iterable using the optional reverse and key arguments. Here is an example of using the key argument to sort items in a tuple by length.
        ```python
        programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
        sorted(programming_languages, key=len)

        # Result
        # ['C++', 'Rust', 'Java', 'Rust', 'Python', 'Python']
        ```

        - Passing a Function: In key=len, len is passed without parentheses so that sorted() receives the function itself. It calls len on each item and uses the returned lengths for sorting.
            * You can create a new list of values sorted in descending order, using the reverse argument like this
        ```python
        programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')

        print(sorted(programming_languages, reverse=True))

        # Result
        # ['Rust', 'Rust', 'Python', 'Python', 'Java', 'C++']
        ```
    
    3. Checking if an Element Exists in a iterable: The in keyword can be used to check if an element exists in the iterable.
    ``` python
    # List verification
    programming_languages = ['Python', 'Java', 'C++', 'Rust']

    'Rust' in programming_languages # True
    'JavaScript' in programming_languages # False

    # Tuple verification
    programming_languages = ('Python', 'Java', 'C++', 'Rust')

    'Rust' in programming_languages # True
    'JavaScript' in programming_languages # False
    ```

    3. Unpacking Values from a List: Unpacking values from a list is a technique used to assign values from a list to new variables.
        - In ordinary unpacking, if the number of variables on the left side of the assignment operator doesn't match the total number of items in the list, then you will receive a ValueError
        - Collecting Remaining Items From a List: To collect any remaining elements from a list, you can use the asterisk (*) operator.
        ``` python
        developer = ['Alice', 34, 'Rust Developer']
        name, age, job = developer # Will produce ValueError.

        developer = ['Alice', 34, 'Rust Developer']
        name, *rest = developer # Name = Alice, Rest = [34, 'Rust Developer']
        ```
    
    4. Slicing iterables: Accessing a portion of an iterable. It is also possible to specify a step interval which determines how much to increment between the indices. Here is an example if you want to extract a list of just even numbers using slicing:
    ```python
    # List manipulation
    numbers = [1, 2, 3, 4, 5, 6]
    numbers[1::2] # [2, 4, 6]

    # Tuple manipulation
    desserts = ('cake', 'pie', 'cookies', 'ice cream')
    desserts[1:3] # ('pie', 'cookies')
    ```

 # Lists
 * The list data type is an ordered sequence of elements that can be composed of strings, numbers, or even other lists. Lists are mutable and use zero-based indexing.
    - Elements can be accessed through positive and negative indexing (Negative indexing is used to access elements starting from the end of the list instead of the beginning at index 0).

* Removing Elements from a List: Elements can be removed from a list using the del keyword
``` python
developer = ['Jane Doe', 23, 'Python Developer']
del developer[1]
print(developer) # ['Jane Doe', 'Python Developer']
```

## List-related built-in functions
1. list(): Lists can also be created using the list() constructor. The list() constructor is used to convert an iterable into a list.
```python
developer = 'Jessica'

print(list(developer)) 
# Result: ['J', 'e', 's', 's', 'i', 'c', 'a']
```
2. len(): function to get the length of a list.

## List methods
1. append(): Used to add an item to the end of the list.
    - It can also be used to add one list at the end of another.
```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.append(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, [6, 8, 10]]
```

2. extend(): Used to add multiple items to the end of a list.
```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.extend(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, 6, 8, 10]
```

3. insert(): Used to insert an item at a specific index in the list.
```python
numbers = [1, 2, 3, 4, 5]
numbers.insert(2, 2.5)

print(numbers) # [1, 2, 2.5, 3, 4, 5]
```

4. remove(): Used to remove an item from the list. 
```python
numbers = [1, 2, 3, 4, 5, 5, 5]
numbers.remove(5)

print(numbers) # [1, 2, 3, 4, 5, 5]
```

5. pop(): Used to remove an item at a specific index from the list and return it.
    - If you don't specify an index for the pop method, then the last item is removed and returned.
```python
numbers = [1, 2, 3, 4, 5]
numbers.pop(1) # The number 2 is returned

numbers = [1, 2, 3, 4, 5]
numbers.pop() # The number 5 is returned
```

6. clear(): Used to remove all items from the list.
```python
numbers = [1, 2, 3, 4, 5]
numbers.clear()

print(numbers) # []
```
7. sort(): The sort() method is used to sort the elements in place. Will modify the original list.
```python
numbers = [19, 2, 35, 1, 67, 41]
numbers.sort()

print(numbers) # [1, 2, 19, 35, 41, 67]
```

8. reverse(): Used to reverse the order of the elements in a list.
```python
numbers = [6, 5, 4, 3, 2, 1]
numbers.reverse()

print(numbers) # [1, 2, 3, 4, 5, 6]
```

## Shared Lists
* Equality and Identity
    - "==" compares values
    - "is" checks whether two names refer to the same object
    - Assigning a list to another name creates an alias, not a copy. Mutations through either name affect the shared list.
```python
items = ['milk']
equal_items = ['milk']
alias = items
print(items == equal_items) # True
print(items is equal_items) # False
print(items is alias) # True

alias.append('eggs')
print(items) # ['milk', 'eggs']
print(alias) # ['milk', 'eggs']
print(equal_items) # ['milk']
```

* Mutation and Parameter Reassignment: Arguments are passed by assignment, so a parameter initially refers to the caller's object. Mutating that list affects the caller's list, even without a return statement. Reassigning the parameter changes only the local name.
```python
def update(items):
    items.append('eggs')
    items = ['bread']

groceries = ['milk']
update(groceries)
print(groceries) # ['milk', 'eggs']
```

* Returning a new list: List concatenation with + creates a new outer list without copying nested objects. A function can return this list for the caller to use or assign. Other aliases still refer to the original list.
```python
def with_extra_item(items):
    return items + ['eggs']

groceries = ['milk']
alias = groceries
groceries = with_extra_item(groceries)
print(groceries) # ['milk', 'eggs']
print(alias) # ['milk']
```

* "+" vs. "+=": For built-in lists, items = items + [...] creates a new list and reassigns the name. items += [...] extends the existing list in place, so aliases see the change. Inside a function, the first operation only reassigns the local parameter, while the second mutates the caller's list.
```python
def add_with_plus(items):
    items = items + ['eggs']

def add_with_plus_equals(items):
    items += ['eggs']

groceries = ['milk']
alias = groceries

add_with_plus(groceries)
print(groceries) # ['milk']
print(alias) # ['milk']

add_with_plus_equals(groceries)
print(groceries) # ['milk', 'eggs']
print(alias) # ['milk', 'eggs']
```

* Mutable Default Arguments: A default list is created once when the function is defined and reused by calls that omit the argument. Use None as the default and create a list inside the function when each such call needs a fresh list. Check items is None, since if not items would also replace an empty list supplied by the caller.
```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print(add_item('milk')) # ['milk']
print(add_item('eggs')) # ['eggs']

groceries = []
add_item('milk', groceries)
print(groceries) # ['milk']
```

* Repeating Nested Lists: [[]] * 3 creates a new outer list with three references to the same inner list. Mutating that inner list is visible through every position. Use [[], [], []] to create three separate inner lists.
```python
rows = [[]] * 3
print(rows[0] is rows[1]) # True
rows[0].append('hello')
print(rows) # [['hello'], ['hello'], ['hello']]
```

# Tuples
* A tuple is a Python data type used to create an ordered sequence of values. Tuples can contain a mixed set of data types.
* Commas create tuples, so parentheses are optional in an assignment. A single-element tuple needs a trailing comma, and an empty tuple is written as ().
```python
coordinates = 10, 20
single_value = (5,)
empty_tuple = ()
```

* Simultaneous Assignment: Python evaluates the expressions on the right before assigning values to the variables on the left. You can create and unpack a tuple in one statement to swap values:
```python
first, second = 10, 20
first, second = second, first
print(first) # 20
print(second) # 10
```

* Returning Tuples: return first, second returns one tuple containing both values. Parentheses are optional, and the returned tuple can be unpacked into variables.
```python
def get_coordinates():
    first = 10
    second = 20
    return first, second

x, y = get_coordinates()
print(x) # 10
print(y) # 20
```

* Comparing Tuples: Python compares tuples lexicographically, from left to right. The first unequal pair determines the result. If all corresponding elements are equal, the shorter tuple is smaller.
```python
print((1, 9) < (2, 0)) # True
print((1, 3) < (1, 5)) # True
print((1, 2) < (1, 2, 3)) # True
print((1, 2) == (1, 2)) # True
```

* Concatenating Tuples: The + operator joins two tuples into a new tuple. To add a tuple as one nested element, wrap it in a one-element tuple with a trailing comma.
```python
releases = ((1, 0, 0), (1, 1, 0))
new_version = (1, 2, 0)
releases = releases + (new_version,)
print(releases) # ((1, 0, 0), (1, 1, 0), (1, 2, 0))
```

## Tuple-related built-in functions
1. tuple(): A tuple constructor. Within the constructor, you can pass in different iterables like strings, lists, and even other tuples.

## Tuple methods
1. count(): Used to determine how many times an item appears in a tuple. 
    - If the specified item in the count() method is not present at all in the tuple, then the return value will be 0.
    - If no arguments are passed to the count() method, then Python will raise a TypeError.

# Loops 
* Both for and while loops can be combined with an else clause, which is executed only when the loop was not terminated by a break.
```python
words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")
```
## Range and their use in loops
1. range(): Used to generate a sequence of integers.
    - Syntax: range(start, stop, step)
    - Required arg: stop argument. An an integer (non-inclusive) that represents the end point for the sequence of numbers being generated.
    - If you don't provide any arguments to the range() function, then you will get a TypeError.
    - The range() function only accepts integers for arguments and not floats. Using floats will also result in a TypeError

2. A range object is immutable, which means it cannot be changed after it is created.

3. The range() function can also be used to create a list of integers by using it with the list constructor. The list constructor is used to convert an iterable into a list. Here is an example of generating a list of even integers between 2 and 10 inclusive.
```python
numbers = list(range(2, 11, 2))
print(numbers) # [2, 4, 6, 8, 10]
```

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

# List Comprehensions
* Definition: List comprehension allows you to create a new list in a single line by combining a loop and an optional condition directly within square brackets. This makes the code shorter and often easier to read.

* You can filter elements by placing an if condition at the end of the list comprehension.
```python
even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)
```

1. Creating Separate Inner Lists: A comprehension evaluates [] on each iteration, creating separate inner lists instead of repeating references to one list. The name _ conventionally signals that the loop variable is intentionally unused; it is still an ordinary variable name.
```python
rows = [[] for _ in range(3)]
print(rows[0] is rows[1]) # False
rows[0].append('hello')
print(rows) # [['hello'], [], []]
```

2. Conditional Expressions in List Comprehensions: You can also use an if/else conditional expression before the for loop to transform elements rather than filter them out.
```python
numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result) # [(1, 'Odd'), (2, 'Even'), (3, 'Odd'), (4, 'Even'), (5, 'Odd')]
```

3. Chained Conditional Expressions: Another conditional expression can follow else. If the first condition is falsy, Python evaluates the next conditional expression.
```python
numbers = [5, 50, 500]
labels = [
    'large' if num > 100
    else 'medium' if num > 10
    else 'small'
    for num in numbers
]
print(labels) # ['small', 'medium', 'large']
```

# Iterable Functions
1. filter(): filter(): Used to filter elements from an iterable based on a condition. It returns an iterator that contains only the elements that satisfy the condition.
```python
words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(word):
    return len(word) > 4

long_words = list(filter(is_long_word, words))
print(long_words) # ['mountain', 'river', 'cloud']
```

2. map(): Returns an iterator that applies a function to each item in an iterable and yields the results.
```python
celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit) # [32.0, 50.0, 68.0, 86.0, 104.0]
```

* Function Arguments to filter() and map(): Pass the function itself without parentheses, as in filter(is_long_word, words) or map(to_fahrenheit, celsius). These functions call the supplied function on each item. Both return iterators, and list() collects their results.

3. sum(): Used to get the sum from an iterable like a list or tuple.
     - You can also pass in an optional start argument which sets the initial value for the summation. It can also be set as a keyword argument as seen in the third example below. 
```python
# Example 1
numbers = [5, 10, 15, 20]
total = sum(numbers)
print(total) # Result: 50

# Example 2
numbers = [5, 10, 15, 20]
total = sum(numbers, 10) # positional argument
print(total) # 60

# Example 3
numbers = [5, 10, 15, 20]
total = sum(numbers, start=10) # keyword argument
print(total) # 60
```

# Lambda Functions
1. Definition: A lambda function in Python is a concise way to create a function without a name (an anonymous function).
    - Best practices for using lambda functions include not assigning them to a variable, keeping them simple and readable, and using them for short, one-off functions.

2. Syntax: A lambda function starts with the lambda keyword, followed by its parameters separated by commas, a colon, and a single expression. The expression's result is returned automatically, without a return statement. For example, lambda a, b: a + b takes two arguments and returns their sum.

3. Higher-Order Functions: A function that accepts another function as an argument is called a higher-order function. Examples include filter(), map(), and sorted().

4. Lambda functions are often used as an argument to another function.
    - map() with Multiple Iterables: You can pass more than one iterable to map(). It passes one item from each iterable to the supplied function on each call, so that function needs one parameter per iterable

```python
numbers = [1, 2, 3, 4, 5]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]

first = [1, 2, 3]
second = [10, 20, 30]
totals = list(map(lambda a, b: a + b, first, second))
print(totals) # [11, 22, 33]
```
</details> <!--End of Python Loops & Sequences block-->

<br>
<details>
<summary> Dictionaries and Sets </summary>

# Dictionaries

## Dictionary methods
1. .get(): Retrieves the value associated with a key. It's similar to the bracket notation you learned in the previous lesson, but its advantage is that you can set a default value, so you won't get an error if the key doesn't exist.
```python
dictionary.get(key, default)
pizza.get('toppings', []) # ['mozzarella', 'basil']
```

2. The .keys() and .values() methods return a view object with all the keys and values in the dictionary, respectively:
```python
pizza.keys()
# dict_keys(['name', 'price', 'calories_per_slice', 'toppings'])

pizza.values()
# dict_values(['Margherita', 8.9, 250, ['mozzarella', 'basil']])
```

3. .items() method returns a view object with all the key-value pairs in the dictionary, including both the keys and the values:
```python
pizza.items()
# dict_items([('name', 'Margherita'), ('price', 8.9), ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])
```

4. .clear() method removes all the key-value pairs from the dictionary:
```python
pizza.clear()
```

5. .pop() method removes the key-value pair with the key that you specify as the first argument and returns its value. If the key doesn't exist, it returns the default value that you specify as the second argument. If the key doesn't exist and you don't pass a default value, a KeyError is raised:
```python
pizza.pop('price', 10)
pizza.pop('total_price') # KeyError

# In Python 3.7 and more recent versions, the .popitem() method removes the last inserted item:
pizza.popitem()
```

6. .update() method updates the key-value pairs with the key-value pairs of another dictionary. If they have keys in common, their values are overwritten.
```python
# In this example, we are updating the pizza dictionary. The price key exists in both of them, so its value will be replaced with 15.
# But total_time is new, so it will be added to the pizza dictionary as a new key-value pair:

pizza.update({ 'price': 15, 'total_time': 25 })

# This is the new dictionary with the updated price and the new total_time. Notice how the price is now 15 and total_time is a new key-value pair:
{
    'name': 'Margherita',
    'price': 15,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil'],
    'total_time': 25
}
```

## Assignment and Shallow Copies
* As you learned with lists, assigning a dictionary to another variable creates an alias. Both names refer to the same object:
```python
settings = {'theme': 'light', 'languages': ['English']}
alias = settings
alias['theme'] = 'dark'

print(settings['theme']) # dark
print(alias is settings) # True
```

* .copy() method: Create a separate outer dictionary
    ```python
    settings = {'theme': 'light', 'languages': ['English']}
    copied_settings = settings.copy()
    copied_settings['theme'] = 'dark'

    print(settings['theme']) # light
    print(copied_settings['theme']) # dark
    print(copied_settings is settings) # False
    ```
    
    - Replacing an entry in copied_settings does not replace the corresponding entry in settings. However, .copy() makes a shallow copy: it creates a new outer dictionary whose keys and values refer to the same objects as those in the original dictionary. Nested mutable objects are still shared:

    ```python
    settings = {'theme': 'light', 'languages': ['English']}
    copied_settings = settings.copy()

    print(copied_settings is settings) # False
    print(copied_settings['languages'] is settings['languages']) # True

    copied_settings['languages'].append('Spanish')
    print(settings['languages']) # ['English', 'Spanish']
    print(copied_settings['languages']) # ['English', 'Spanish']
    ```

    * The two dictionaries are different objects, but their languages entries refer to the same list. Appending to that list is visible through both dictionaries. Replacing copied_settings['languages'] with a new list would instead change only that entry in the copy.
    
    * You can also create a shallow copy by passing a dictionary to dict():
    ```python
    settings = {'theme': 'light', 'languages': ['English']}
    copied_settings = dict(settings)

    print(copied_settings is settings) # False
    print(copied_settings['languages'] is settings['languages']) # True
    ```

* Like .copy(), dict(settings) creates a new outer dictionary, but the nested list is still shared. Replacing an entry in either dictionary affects only that dictionary, while changing the shared list is visible through both.

## Mutating a Dictionary through a Function Parameter
* The same argument-passing rules you learned with lists apply to dictionaries. A parameter initially refers to the object passed as an argument. Updating an entry through that parameter mutates the shared dictionary:

```python
def set_theme(settings, theme):
    settings['theme'] = theme
    return 'Theme updated'

preferences = {'theme': 'light'}
status = set_theme(preferences, 'dark')

print(status) # Theme updated
print(preferences) # {'theme': 'dark'}
```

- The function returns a status string, while preferences changes through the shared reference. Returning a value and mutating an object are separate effects. The function does not need to return the dictionary for the changes to be visible outside the function. Reassigning the local parameter to a different dictionary would not replace the dictionary referenced by preferences.

## Using a Dictionary as a Default Argument
* Recall that a default list is created when the function is defined and reused across calls that omit the argument. A default dictionary behaves the same way:
```python
def add_setting(key, value, settings={}):
    settings[key] = value
    return settings

print(add_setting('theme', 'dark')) # {'theme': 'dark'}
print(add_setting('language', 'English')) # {'theme': 'dark', 'language': 'English'}
```

* The second call reuses the dictionary changed by the first call. This means settings accumulate across independent calls, even though each call has its own local parameter name.

* When each call should start with a fresh dictionary, use the None default pattern:

```python
def add_setting(key, value, settings=None):
    if settings is None:
        settings = {}
    settings[key] = value
    return settings

print(add_setting('theme', 'dark')) # {'theme': 'dark'}
print(add_setting('language', 'English')) # {'language': 'English'}

preferences = {}
add_setting('theme', 'dark', preferences)
print(preferences) # {'theme': 'dark'}
```

* Each call that omits settings, or passes None, creates a fresh dictionary. Passing an existing dictionary still lets the function mutate that object. Use settings is None here: if not settings would also match an empty dictionary passed as an argument and replace it with a new local dictionary.

# Sets
* Sets are mutable and unordered, which means that their elements are not stored in any specific order, so you cannot use indices or keys to access them. Sets can contain numbers, strings, and tuples of numbers and strings. They do not store duplicate values.
    - A tuple containing a list cannot be a set element, even though the tuple itself is immutable. And they support mathematical set operations, including union, intersection, difference, and symmetric difference.

* Creating a Set: To define a set, you just need to write its elements within curly braces and separate them with commas.
    - Creating an empty set requires the use of the set() function.
```python
my_set = {1, 2, 3, 4, 5}

set() # Set
{}    # Dictionary
```

## Set Methods
1. .add(): Adds elements to a set. Need to pass a new element as an argument.
```python
my_set.add(6)

# In our example, the new set would be: {1, 2, 3, 4, 5, 6}

# If you try to add an element that is already in the set, only one will be kept. In this case, we already have the number 5 in the set
my_set.add(5)

# So the set will not change: {1, 2, 3, 4, 5, 6}
```

2. .remove() or .discard(): Removes an element from the set. Both require an element to be passed as an argument.
    - .remove() method will raise a KeyError if the element is not found, 
    - .discard() method will not
```python
my_set.remove(4)
my_set.discard(4)
```

3. .clear(): Removes all the elements from the set.
```python
my_set.clear()
```

### Comparing Sets
Python sets also have powerful methods that perform common mathematical set operations.

4. .issubset() and the .issuperset(): Check if a set is a subset or superset of another set, respectively.
```python
my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}

print(your_set.issubset(my_set)) # False
print(my_set.issuperset(your_set)) # False
```

5. .isdisjoint(): Checks if two sets are disjoint, which means they don't have any elements in common. 
```python
print(my_set.isdisjoint(your_set)) # False
```

## Using Set Operators
1. The union operator "|": Returns a new set with all the elements from both sets.
```python
my_set | your_set # {1, 2, 3, 4, 5, 6}
```

2. The intersection operator "&": Returns a new set with only the elements that the sets have in common
```python
my_set & your_set # {2, 3, 4}
```

3. The difference operator "-": Returns a new set with the elements of the first set that are not in the other sets.
```python
my_set - your_set # {1, 5}
```

4. The symmetric difference operator "^": Returns a new set with the elements that are either in the first or the second set, but not both.
```python
my_set ^ your_set # {1, 5, 6}
```

* Each one of these operators also has its corresponding compound assignment operator if you add the equal sign next to it. These operators automatically assign the resulting set to the first set in the expression:
```python
|= &= -= ^=

my_set -= your_set

# After this, my_set will be updated to {1, 5}
print(my_set) # {1, 5}
```

## Checking If an Element Is in a Set
You can check if an element is in a set or not with the "in" operator.

</details> <!--End of Python Dictionaries & Sets block-->

<br>
<details>
<summary> Modules & Standard Library </summary>

</details> <!--End of Python Modules & Standard Library block-->

<br>

<details>
<summary> Error Handling </summary>
</details> <!--End of Python Error Handling block-->

<br>

<details>
<summary> Classes & Objects </summary>
</details> <!--End of Python Classes & Objects block-->

<br>

<details>
<summary> Object-Oriented Programming </summary>
</details> <!--End of Python Object-Oriented Programming block-->

<br>

<details>
<summary> Python DSA Cheatsheet </summary>
A concise reference for Python Data Structures, Algorithms, time complexities, and core interview code templates.

---

## 1. Lists (Dynamic Arrays)
* **Create & Initialize:** `arr = [0] * n` (1D) | `grid = [[0] * cols for _ in range(rows)]` (2D — *never* use `[[0] * cols] * rows`, which copies row references)
* **Add / Remove (End):** `arr.append(x)` $O(1)$ | `arr.pop()` $O(1)$
* **Add / Remove (Arbitrary):** `arr.insert(i, x)` $O(n)$ | `arr.pop(i)` $O(n)$
* **Reverse & Sort:**
  * In-place: `arr.reverse()` $O(n)$ | `arr.sort(key=lambda x: (x[0], -x[1]))` $O(n \log n)$
  * New copy: `sorted(arr, reverse=True)` $O(n \log n)$
* **Enumerate & Zip:**
  * `for i, val in enumerate(arr):` (index + value)
  * `for a, b in zip(arr1, arr2):` (iterate two lists together)

---

## 2. Hash Maps & Sets (`dict`, `set`, `collections`)
* **Set Operations:** `s = set()` | `s.add(x)` | `s.remove(x)` (raises `KeyError` if missing) | `s.discard(x)` (safe remove) | `x in s` $O(1)$
* **Set Math:** `s1 & s2` (intersection) | `s1 | s2` (union) | `s1 - s2` (difference)
* **Dictionary Basics:** `d = {}` | `d.get(k, 0)` (safe lookup with default) | `del d[k]` $O(1)$
* **Frequency Counting:**
```python
from collections import Counter

counts = Counter(arr)          # {'a': 3, 'b': 1}
counts.most_common(2)          # Top 2 elements as (item, count) tuples
```
* **Adjacency Lists / Grouping:**
```python
from collections import defaultdict

graph = defaultdict(list)      # Automatically initializes missing keys as []
graph[u].append(v)
```

---

## 3. Stacks & Queues (`list`, `deque`)
* **Stack (LIFO):** Use a standard `list`.
  * `stack.append(x)` (push) $O(1)$ | `stack.pop()` (pop) $O(1)$ | `stack[-1]` (peek) $O(1)$
* **Queue (FIFO):** Always use `collections.deque` (double-ended queue).
```python
from collections import deque

q = deque([start])
q.append(x)                    # Add right O(1)
q.appendleft(x)                # Add left O(1)
q.popleft()                    # Pop left O(1) — list.pop(0) is O(n)
```

---

## 4. Heaps / Priority Queues (`heapq`)
Python only has a **min-heap** built in. All operations mutate a standard list in place.

```python
import heapq

heap = [3, 1, 4]
heapq.heapify(heap)              # Convert list to min-heap in O(n)
heapq.heappush(heap, 2)          # Push in O(log n)
smallest = heapq.heappop(heap)   # Pop smallest in O(log n)
peek = heap[0]                   # Peek smallest in O(1)

# Max-Heap Workaround: negate values on push and pop
max_heap = []
heapq.heappush(max_heap, -val)
largest = -heapq.heappop(max_heap)

# Top K Elements Shortcut
heapq.nlargest(k, arr)           # O(n log k)
heapq.nsmallest(k, arr)          # O(n log k)
```

---

## 5. Binary Search (`bisect`)
Requires a **sorted** list. Runs in $O(\log n)$.

```python
import bisect

arr = [1, 3, 3, 5, 7]
bisect.bisect_left(arr, 3)       # Returns 1 (first index where 3 can be inserted)
bisect.bisect_right(arr, 3)      # Returns 3 (index after the last 3)
```

---

## 6. Strings & Math Helpers
* **Fast String Building:** `"".join(char_list)` $O(n)$ (avoid `s += char` inside loops)
* **ASCII Conversions:** `ord('a')` -> `97` | `chr(97)` -> `'a'` | `ord(c) - ord('a')` -> `0..25`
* **Infinity & Bounds:** `float('inf')` and `float('-inf')` (or `math.inf`)
* **Division & Modulo:** `a // b` (floor division) | `divmod(a, b)` -> `(a // b, a % b)`
* **Recursion Limit (for deep DFS):**
```python
import sys
sys.setrecursionlimit(10**6)
```

---

## 7. Core Algorithm Templates

### Binary Search (Standard & Condition-Based)
```python
def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
```

### Sliding Window (Variable Size)
```python
def sliding_window(nums):
    left = 0
    window_state = 0
    best = 0

    for right in range(len(nums)):
        window_state += nums[right]

        while window_state > TARGET_CONDITION:
            window_state -= nums[left]
            left += 1

        best = max(best, right - left + 1)
    return best
```

### Breadth-First Search (BFS — Graph / Shortest Path)
```python
from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    steps = 0

    while queue:
        for _ in range(len(queue)):
            node = queue.popleft()
            if node == TARGET:
                return steps
            for neighbor in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        steps += 1
    return -1
```

### Depth-First Search (DFS — Recursive Grid / Graph)
```python
def dfs(grid, r, c, visited):
    rows, cols = len(grid), len(grid[0])
    if (
        r < 0 or r >= rows or
        c < 0 or c >= cols or
        (r, c) in visited or
        grid[r][c] == 0
    ):
        return

    visited.add((r, c))
    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        dfs(grid, r + dr, c + dc, visited)
```

### Backtracking (Subsets / Combinations)
```python
def backtrack(nums):
    res = []

    def dfs(start, path):
        res.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1, path)
            path.pop()

    dfs(0, [])
    return res
```

### Dynamic Programming (Top-Down Memoization)
```python
from functools import lru_cache

def solve_dp(n):
    @lru_cache(None)
    def dp(i):
        if i <= 1:
            return i
        return dp(i - 1) + dp(i - 2)

    return dp(n)
```

---

## 8. Quick Complexity Reference

| Structure / Operation | Average Time | Worst Time |
| :--- | :--- | :--- |
| `list` append / pop end | $O(1)$ | $O(1)$ |
| `list` insert / `pop(0)` / `x in list` | $O(n)$ | $O(n)$ |
| `deque` append / `popleft` | $O(1)$ | $O(1)$ |
| `set` / `dict` lookup, insert, delete | $O(1)$ | $O(n)$ |
| `heapq` push / pop | $O(\log n)$ | $O(\log n)$ |
| `sorted()` / `list.sort()` (Timsort) | $O(n \log n)$ | $O(n \log n)$ |
</details> <!--End of Python DSA Cheatsheet block-->

</details> <!-- End of Python Toolkit block-->

<br>


<details>
<summary>2. Java Toolkit</summary>
</details> <!-- End of Java Toolkit block-->

</details> <!-- End of Programming Toolbox block-->

<br>

---

<details>
<summary><b> System Design Toolbox </b></summary>
</details> <!-- End of System Design Toolbox block-->

<br>

---

<details>
<summary><b> AWS & Cloud Toolbox </b></summary>
</details> <!-- End of AWS & Cloud Toolbox block-->

<br>

---

<details>
<summary><b> SQL / API / Backend Toolbox </b></summary>
</details> <!-- End of SQL / API / Backend Toolbox block-->

<br>

---

<details>
<summary><b> Containerization Toolbox </b></summary>
</details> <!-- End of Containerization Toolbox block-->