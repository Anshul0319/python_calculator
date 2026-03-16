num1=float(input("Enter the number:"))
operation= input("+-/*%:")
num2= float(input("Enter the number:"))
if operation== '+':
  print("Result:", num1+num2)
elif operation== '-':
  print("Result:", num1-num2)
elif operation== '/':
  print("Result:", num1/num2)
elif operation== '*':
  print("Result:", num1*num2)
elif operation== '%':
  print("Result:", num1%num2)
else:
  print(InvalidOperation)