# Python

## String interpolation
The process of inserting variables and expressions into a string is called string interpolation. Python has a category of string called f-strings (short for formatted string literals), which allows you to handle interpolation with a compact and readable syntax.

F-strings start with f (either lowercase or uppercase) before the quotes, and allow you to embed variables or expressions inside replacement fields indicated by curly braces ({})
```python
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