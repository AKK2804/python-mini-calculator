#MINI PROJECT 1 : CALCULATOR FOR TWO NUMBERS
print("......\n.WELCOME TO SIMPLE CALCULATOR.\n......")

a = float(input("type first number : "))
b = float(input("type second number : "))
    
print("for sum press '+' ,\n for difference press '-' ,\n for multiplication press '*' ,\n for division press '/' ,\n for remainder press '%' ,\n for a^b press '**' ")

operator = input("Enter operator (+, -, *, /, %, **): ")

  
if operator == "+" :
    print("RESULT IS :" , a + b )
elif operator == "-" :
    print( "RESULT IS :" ,a - b)
elif operator == "*" :
    print("RESULT IS :" , a * b)
elif operator == "/" :
    if(b == 0):
        print("RESULT IS NOT DEFINED")
    else:    
        print( "RESULT IS :" ,a / b)
elif operator == "%" :
    if(b == 0):
        print("RESULT IS NOT DEFINED")
    else:    
        print("RESULT IS :" , a % b)
elif operator == "**" :
    print("RESULT IS :" , a ** b)            
else:
    print("OPERATOR INVALID")        

while True:
    
    print("To CONTINUE press - 'c'.\nTo EXIT press - 'e'")
    command = input("you wish to continue(c) or exit(e) : ")
    if command == 'e':
        print("EXITING CALCULATOR..BYE!")
        break
    elif command == 'c':
        print("OK")

    a = float(input("type first number : "))
    b = float(input("type second number : "))
    
    print("for sum press '+' ,\n for difference press '-' ,\n for multiplication press '*' ,\n for division press '/' ,\n for remainder press '%' ,\n for a^b press '**' ")
    operator = input("Enter operator (+, -, *, /, %, **) : ")

    
    if operator == "+" :
        print("RESULT IS :" ,a + b )
    elif operator == "-" :
        print( "RESULT IS :" ,a - b)
    elif operator == "*" :
        print("RESULT IS :" , a * b)
    elif operator == "/" :
        if(b == 0):
            print("RESULT IS NOT DEFINED")
        else:    
            print("RESULT IS :" , a / b)
    elif operator == "%" :
        if(b == 0):
            print("RESULT IS NOT DEFINED")
        else:    
            print("RESULT IS :" , a % b)
    elif operator == "**" :
        print("RESULT IS :" , a ** b)            
    else:
        print("RESULT IS operator invalid")        
                
   