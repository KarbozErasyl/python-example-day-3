my_str = "Hello world"

print(my_str[0])  # H
print(my_str[6])  # w
print(my_str[-1]) # d

my_str = 'Hello world'
print(my_str[1:4]) # ell
my_str = 'Hello world'
print(my_str[:7])  # Hello w
my_str = 'Hello world'
print(my_str[8:])  # rld
my_str = 'Hello world'
print(my_str[8:])  # rld
print(my_str)  # Hello world
my_str = 'Hello world'
print(my_str[:])  # Hello world
my_str = 'Hello world'
print(my_str[0:11:2])  # Hlowrd string[start:stop:step]
my_str = 'Hello world'
print(my_str[::-1]) # dlrow olleH
my_str = 'hello world'

uppercase_my_str = my_str.upper()
print(uppercase_my_str)  # HELLO WORLD
my_str = 'Hello World'

lowercase_my_str = my_str.lower()
print(lowercase_my_str)  # hello world
my_str = '  hello world  '

trimmed_my_str = my_str.strip() #strip() removes leading and trailing whitespace
print(trimmed_my_str)  # "hello world"
my_str = 'hello world'

replaced_my_str = my_str.replace('hello', 'hi')
print(replaced_my_str)  # hi world

my_str = 'hello world'

split_words = my_str.split()
print(split_words)  # ['hello', 'world']
my_list = ['hello', 'world']

joined_my_str = ' '.join(my_list)
print(joined_my_str)  # hello world
my_str = 'hello world'

starts_with_hello = my_str.startswith('hello')
print(starts_with_hello)  # True
my_str = 'hello world'

ends_with_world = my_str.endswith('world')
print(ends_with_world)  # True
my_str = 'hello world'

world_index = my_str.find('world')
print(world_index)  # 6
my_str = 'hello world'

o_count = my_str.count('o')
print(o_count)  # 2
my_str = 'hello world'

capitalized_my_str = my_str.capitalize()
print(capitalized_my_str)  # Hello world
my_str = 'hello world'

is_all_upper = my_str.isupper()
print(is_all_upper)  # False
my_str = 'hello world'

is_all_lower = my_str.islower()
print(is_all_lower)  # True
my_str = 'hello world'

title_case_my_str = my_str.title()
print(title_case_my_str)  # Hello World
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)
years_experience = 5
experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)
position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)
employee_code = 'DEV-2026-JD-001'
department = employee_code[0:3]
print(department)
year_code = employee_code[4:8]
print(year_code)
initials = employee_code[9:11]
print(initials)
last_three = employee_code[-3:]
print(last_three)
