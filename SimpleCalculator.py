num1 = float(input("Enter the first Number: "))
num2 = float(input("Enter the Second Number: "))

print("Choose(+,-,*,%): ")
enter=input("Enter the operator: ")
if enter== "+":
   result = num1+num2

   print("Result: ",result)
elif enter == "-":
   result= num1-num2

elif enter == "*":
   result= num1*num2

elif enter == "%":
   if num2!= 0:
      result=num1*num2

   else:
      result= "Error division by zero."


else:
   result="invalid operator."
  
  
  
print("Result: ",result)




