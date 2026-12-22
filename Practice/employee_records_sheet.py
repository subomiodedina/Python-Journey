'''
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)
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
print (last_three)


#Build an Employee Profile Validator
email = 'alice.johnson@company.com'
print(f'Email: {email}')

at_position = email.find('@')
print(f'Position of @: {at_position}')

username = email[:at_position]
print(f'Username: {username}')

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

messy_name = '  sARaH dAVis  '
print(f"Original name: '{messy_name}'")

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()
print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")

name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')

at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]

print(f'Email: {clean_email}')
print(f'Username: {email_user}')

display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone with dashes: {phone}')
print(f'Phone without dashes: {phone_clean}')

full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')

rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')

employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')
ends_with_com = clean_email.endswith('.com')

print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')

dot_count = clean_email.count('.')
dash_count = employee_code.count('-')

print (f'Dots in email: {dot_count}')
print (f'Dashes in code: {dash_count}')


my_int_1 = 56
my_int_2 = -4

print (type(my_int_1))
print (type(my_int_2))

#Addition
sum_of_ints = my_int_1 + my_int_2
print (sum_of_ints)

#Subtraction
subtraction_of_ints = my_int_1 - my_int_2
print (subtraction_of_ints)

#Multiplication
multi_of_ints = my_int_1 * my_int_2
print (multi_of_ints)

#Division
div_of_ints = my_int_1 / my_int_2
print (div_of_ints)

my_float_1 = 17.59
my_float_2 = 24.08

#Float addition
sum_of_floats = my_float_1 + my_float_2
print (sum_of_floats)

#Float subtraction
sub_of_floats = my_float_1 - my_float_2
print (sub_of_floats)

#Float Multiplication
multi_of_floats = my_float_1 * my_float_2
print (multi_of_floats)

#Float Division
div_of_floats = my_float_1 / my_float_2
print (div_of_floats)

#Addition of Integer and Float
sum_of_int_and_float = my_int_1 + my_float_1
print (sum_of_int_and_float)


running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

tip = running_total * 0.25
print(f'Tip amount: {tip:.2f}')

running_total += tip
print (f'Total with tip: {running_total:.2f}')

final_bill = running_total / num_of_friends
print (f'Bill per person: {final_bill:.2f}')

each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}')
'''

