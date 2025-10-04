



Expression = input("Expression:")

x, operator, z = Expression.split(" ")

x = int(x)    
z = int(z)

if operator == "+":
    print(x + z)
elif operator == "-":
    print(x - z)
elif operator == "*":
    print(x * z)
elif operator == "/":
    print(f"{(x / z):.1f}")
else:
    print("Unknown operator")
    
 


        