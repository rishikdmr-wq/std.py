print("="*40)
print("  STUDENT PERFORMANCE ANALYZER")
print("="*40)
name = input("enter student name:")
maths = float(input("enter maths marks:"))
python = float(input("enter python marks:"))
dbms = float(input("enter dbms marks:"))
cnip = float(input("enter cnip maks:"))
ai = float(input("enter ai marks:"))
total = maths + python + dbms + cnip + ai
percentage = total/5
if percentage>=90:
    grade ="A+"
elif percentage>=80:
    grade = "A"
elif percentage>=70:
    grade = "B" 
elif percentage>=60:
    grade = "c"
elif percentage>=50:
    grade = "D"
else:
    grade = "F"
if percentage>=40:
     result = "PASS"
else:
    result = "FAIL"
print("\n"+"+"*40)    
print("   STUDENT RESULT")
print("="*40)
print("student name:",name)
print("maths  :",maths)
print("python  :",python)
print("bdms    :",dbms)
print("cnip    :",cnip)
print("ai     :",ai)
print("total marks :",total,"/500")
print("percentage :",round(percentage,2),"%")
print("Grade  :",grade)
print("Result  :",result)
print("="*40)
print("  thank you for using the analyzer!")


