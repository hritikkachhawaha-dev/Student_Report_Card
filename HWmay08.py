# Student Report Card Project

# First we have to take input from student 
name = input("Enter Student Name:-")
batch_no = int(input("Enter Batch No:-"))
print("="*40)

# Now we have to take marks of 5 subjects
python = int(input("Enter Python Marks:-"))
html = int(input("Enter HTML Marks:-"))
css = int(input("Enter CSS Marks:-"))
js = int(input("Enter JS Marks:-"))
sql = int(input("Enter SQL Marks:-"))
print("="*40)

# Now we have to calculate total marks and percentage
total = python + html + css + js + sql
percentage = (total/500)*100
# Now we have to print the grade
if percentage >= 90:
    grade = "A+ Grade"
elif percentage  >= 85:
    grade = "A Grade"
elif percentage >=75:
    grade = "B Grade"
elif percentage >= 60:
    grade = "C Grade"
elif percentage >= 35:
    grade = "D Grade"
else:
    grade = "Fail"
    
# Now we have to print the report card
print("="*40)
print("The Kiran Academy Report Card")
print("-"*40)
print(f'Name of Student :- {name:>18}')
print(f'Batch No is :- {batch_no:>20}')
print("-"*40)
print(f'{"Subject Name":<20}{"Marks Obtained":>20}')
print("-"*40)
print(f'{"Python":<15}{python:>20}')
print(f'{"HTML":<15}{html:>20}')
print(f'{"CSS":<15}{css:>20}')
print(f'{"JS":<15}{js:>20}')
print(f'{"SQL":<15}{sql:>20}')
print("-"*40)
print(f'{"Total Marks":<20}{total:>15}')
print(f'{"Percentage":<20}{percentage:>15.2f}')
print(f'{"Grade":<20}{grade:>15}')
print("="*40)
if grade == "Fail":
    print("Better Luck Next Time")
else:
    print(f"Congratulations! \n You have passed the exam by getting {grade}")