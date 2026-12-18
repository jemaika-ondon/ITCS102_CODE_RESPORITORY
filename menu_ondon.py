# final project
# menu
# python fundametal learning program
print('\n------- WELCOME TO PYTHON FUNDAMENTAL LEARNING PROGRAM -------\n')

name = input("Enter your name: ") .title()
print(f"Let's Learn With Me!! {name}")

response = input('Do you want to learn python programming?(yes/no) __ ') .title()

if response == 'Yes':
    print(f'Welcome to Python Programming Learning Program {name}!!')
else:
    print(f'Alright, {name}. Maybe next time!')
    
while response == 'Yes':
    print('\n ---------- M E N U ----------\n')
    print('1  PRINT STATEMENTS')
    print('2  VARIABLES')
    print('3  ESCAPE SEQUENCE')
    print('4  OPERATORS')
    print('5  CONDITIONAL')
    print('6  LOOPS')
    print('7  LISTS')
    print('8  FUNCTION')
    print('0  --EXIT--')
    pick = int(input('\nPick Which You Want to Learn --  '))
    
    if pick == 1:
        print("\nPrint Statements!!\n")
        while pick == 1:
            print('\n ----- S U B M E N U -----\n')
            print('[1] DEFINITION ')
            print('[2] EXAMPLE ')
            print('[3] CODE STUCTURE ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')
            choose = int(input('\nWhat would you like to explore? ^-^ : '))
            if choose == 1:
                print('\nPrint Statements are used to show information on the screen. They let your Python program display text, numbers, or results to the user.\nIn simple term: A print statement tells the computer, \"Display this on the screen.\"')
            elif choose == 2:
                print('\nEXAMPLE\n')
            elif choose == 3:
                print('\nCode Structure')
                print('\nprint = command that displays information\n() = holds the information to display\n\"Welcome to Python!\" = the message that will appear\n\nOUTPUT:\n Welcome to Pyhton!')
            elif choose == 4:
                print('\n--- TRY IT YOURSELF ---')
                name = input('Enter your name: ')
                age = int(input('Enter your age: '))
                color = input('Enter you favorite color: ')
                print('\n--- OUTPUT ---')
                print(f'Hello! My name is {name}')
                print(f'I am {age} years old')
                print(f'My favorite color is {color}')
            elif choose == 0:
                print('\n--- RETURN TO MAIN MENU ---\n')
                break
            else:
                print('Invalid input. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ') .title()
            if con == 'Yes':
                continue
            else:
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
         
    elif pick == 2:
        print('\nVariables!!\n')
        while pick == 2:
            print('\n ----- S U B M E N U -----\n')
            print('[1] DEFINITION ')
            print('[2] DIFFERENT DATA TYPES ')
            print('[3] USER INPUT EXAMPLE ')
            print('[4] EXAMPLE (ACTIVITY) ')
            print('[5] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU')
            choose = int(input('\nWhat would you like to explore? ^-^ : '))
            if choose ==1:
                print('\nDEFINITION:\nUsed to store and manage data or information in a program.')
            elif choose == 2:
                print('\nDATA TYPES:\nDifferent kinds of data that can be stored in a variable, such as numbers, text, and true or false values.\n')
                while choose == 2:
                    print('\n--- DATA TYPES ---\n')
                    print('[1] INTEGER ')
                    print('[2] FLOAT ')
                    print('[3] STRING ')
                    print('[4] BOOLEAN ')
                    print('[0] RETURN TO SUBMENU')
                    mine = int(input('What data types you like to explore? ^-^ : '))
                    if mine == 1:
                        print('\nINTEGER(int)\nWhole numbers without decimal points.\nEXAMPLE:\nage = 19')
                    elif mine == 2:
                        print('\nFLOAT\nNumbers with decimal points.\nEXAMPLE:\nheight = 5.5')
                    elif mine == 3:
                        print('\nSTRING(str)\nText or characters enclosed in quatation marks.\nEXAMPLE:\nname = \"Fujimoto\"')
                    elif mine == 4:
                        print('\nBOOLEAN(bool)\nA value that can only be True or False.\nEXAMPLE:\nis_student = True')
                    elif mine == 0:
                        print('\n--- RETURN TO SUBMENU ---\n')
                        break
                    else:
                        print('INVALID INPUT. Please select from the given options.')
                        continue 
                          
                    con = input('\nDo you want to continue? (yes/no):  ') .title()
                    if con == 'Yes':
                        continue 
                    else: 
                        print('OKAY, SEE YOU NEXT TIME!!')
                        exit()
                    
            elif choose == 3:
                print('\nUSER INPUT\n-Allows the user to enter information or answer into the program using \"input()\"\nEXAMPLE:\nname = input("Enter your name: )')
            elif choose == 4:
                print('example')
            elif choose == 5:
                print('\n--- TRY IT YOURSELF ---\n')
                print('Enter 4 different values and identify its data type.')
                values = []
                for j in range(4):
                    value = input(f'Enter value {j + 1}:')
                    if value.lower() in ['true','false']:
                        data_type = 'BOOLEAN'
                    elif value.lstrip('-').isdigit():
                        data_type = 'INTEGER'
                    elif value.replace('.','', 1).lstrip('-').isdigit():
                        data_type = 'FLOAT'
                    else:
                        data_type = 'STRING'
                    values.append((value,data_type))
                print('\n--- OUTPUT ---')
                for value, data_type in values:
                    print(value, '=', data_type)
            elif choose == 0:
                print('\n--- RETURN TO MAIN MENU ---\n')
                break
            else:
                print('INVALID INPUT. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ') .title()
            if con == 'Yes':
                continue 
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
                            
    elif pick == 3:
        print('\n--- ESCAPE SEQUENCE ---')
        while pick == 3:
            print('\n----- S U B M E N U -----\n')
            print('[1] DEFINITION ')
            print('[2] TYPES OF ESCAPE SEQUENCE ')
            print('[3] EXAMPLE (ACTIVITY) ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU')
            potato = int(input('\nWhat would you like to explore? ^-^ : '))
            if potato == 1:
                print('\n--- DESFINITION ---')
                print('Special characters used to control text is diplayed in Pyhton, such as adding new lines, spaces, or symbols.')
            elif potato == 2:
                print('\n--- TYPES OF ESCAPE SEQUENCE ---')
                print('\nNEW LINE (\\n) -- Moves text to a new line.')
                print('TAB (\\t) -- Adds extra space between text.')
                print('BACKLASH (\\\) -- Displays a blackslash.')
                print("SINGLE QUOTE (\\') -- Displays a single quatation mark.")
                print('DOUBLE QUOTE (\\") -- Displays a double quatation mark.')
                print('CARRIAGE RETURN (\\r) -- Moves the cursor to the beginning of the line.')
                print('BACKSPACE (\\b) -- Moves the cursor one space backward.')
            elif potato == 3:
                print('\n--- EXAMPLE ---')
            elif potato == 4:
                print('\n--- TRY IT YOURSELF ---')
                word1 = input('Enter your first word: ')
                word2 = input('Enter your seconr word: ')
                print('\n--- OUTPUT ---')
                print('NEW LINE: ')
                print(f'{word1} \n {word2}')
                print('\nTAB: ')
                print(f'{word1} \t {word2}')
                print('\nQUOTATION MARK:')
                print(f'\" {word1} \"')
            elif potato == 0:
                print('\n--- RETURN TO MAIN MENU ---')
                break
            else:
                print('INVALID INPUT. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
                            
    elif pick == 4:
        print('\n--- OPERATORS ---')
        while pick == 4:
            print('\n----- S U B M E N U -----')
            print('[1] DEFINITION ')
            print('[2] TYPES OF OPERATORS ')
            print('[3] EXAMPLE (ACTIVITY) ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')
            cocoa = int(input('\nWhat would you like to explore? ^-^ :  '))
            if cocoa == 1:
                print('\n--- DEFINITION ---')
                print('Symbols used to perform operations on values and variables in Python.')
            elif cocoa == 2:
                while cocoa == 2:
                    print('\n--- TYPES OF OPERATORS ---')
                    print('[1] ARITHMETIC OPERATORS ')
                    print('[2] ASSIGNMENT OPERATORS ')
                    print('[3] RELATIONAL OPERATORS ')
                    print('[4] LOGICAL OPERATORS ')
                    print('[0] RETURN TO SUBMENU')
                    jade = int(input('\nWhat types of operators you want to explore? ^-^ : '))
                    if jade == 1:
                        print('\n----- 1 ARITHMETIC OPERATORS ----- \nUsed to perform mathematical calculations.')
                        print('\nOPERATOR\t\tMEANING\t\t\t\tEXAMPLE')
                        print('+\t\t\tAddition\t\t\t5 + 3 = 8\n-\t\t\tSubtraction\t\t\t5 - 3 =2\n*\t\t\tMultiplication\t\t\t5 * 3 = 15\n/\t\t\tDivision\t\t\t6 / 3 = 2\n%\t\t\tModulus\t\t\t\t5 % 2 = 1\n**\t\t\tExponentaition\t\t\t2 ** 3 = 8\n//\t\t\tFloop Division\t\t\t7 // 2 = 3 ')
                    elif jade == 2:
                        print('\n----- 2 ASSIGNMENT OPERATORS ----- \nUsed to assign or update values in variables.')
                        print('\nOPERATORS\t\tEXAMPLE\t\t\tMEANING')
                        print('=\t\t\tx = 5\t\t\tAssign 5 to x\n+=\t\t\tx += 2\t\t\tAdd 2 to x\n-=\t\t\tx -= 2\t\t\tSubtract 2 from x\n*=\t\t\tx *= 2\t\t\tMultiply x by 2\n/=\t\t\tx /= 2\t\t\tDivide x by 2')
                    elif jade == 3:
                        print('\n----- 3 RELATIONAL OPERATORS ----- \nUsed to compare two values. The result is True or False.')
                        print('\nOPERATOR\t\t\tMEANING\t\t\tEXAMPLE')
                        print('==\t\t\tEqual to\t\t\t5 == 5\n!=\t\t\tNot equal to\t\t\t5 != 3\n>\t\t\tGreater than\t\t\t5 > 3\n<\t\t\tLess than\t\t\t3 < 5\n>=\t\t\tGreater than or equal to\t5 >= 5\n<=\t\t\tLess than or equal to\t\t3 <= 5')
                    elif jade == 4:
                        print('\n----- 4 LOGICAL OPERATORS ----- \nUsed to combine multiple conditions.')
                        print('\nOPERATOR\t\t\tMEANING\t\t\t\t\tEXAMPLE')
                        print('and\t\t\tBoth conditions must be True\t\t\t5 > 3 and 4 > 2\nor\t\t\tAt least one condition must be True\t\t5 > 3 or 2 > 4\nnot\t\t\tReverse the result\t\t\t\tnot(5 > 3)')
                    elif jade == 0:
                        print('\n--- RETURN TO SUBMENU ---')
                        break
                    else:
                        print('INVALID INPUT. Please select from the given options.')
                        continue
                    
                    con = input('\nDo you want to continue? (yes/no):  ').title()
                    if con == 'Yes':
                        continue
                    else: 
                        print('OKAY, SEE YOU NEXT TIME!!')
                        exit()
            elif cocoa == 3:
                print('\n--- EXAMPLE (ACTIVITY)')
            elif cocoa == 4:
                while cocoa == 4:
                    print('\n--- TRY IT YOURSELF ---')
                    print('[1] ARITHMETIC OPERATORS')
                    print('[2] ASSIGNMENT OPERATORS ')
                    print('[3] RELATIONAL OPERATORS ')
                    print('[4] LOGICAL OPERATORS ')
                    print('[0] RETURN TO SUBMENU')
                    your = int(input('\nWhat would you like to try first? ^-^ : '))
                    if your == 1:
                        print('\n--- ARITHMETIC OPERATOR PRACTICE ---')
                        num1 = eval(input('Enter your first number: '))
                        num2 = eval(input('Enter your second numbber: '))
                        print('\nChoose an operator: \n1 ADDITION (+)\n2 SUBTRACTION (-)\n3 MULTIPLICATION (*)\n4 DIVISION (/)')
                        choice = int(input('\nEnter your choice of operator: '))
                        if choice == 1:
                            print('Result:', num1 + num2 )
                        elif choice == 2:
                            print('Result:', num1 - num2)
                        elif choice == 3:
                            print('Result:', num1 * num2)
                        elif choice == 4:
                            if num2 != 0:
                                print('Result:', num1 / num2)
                            else:
                                print('Cannot divide by zero!')
                        else:
                            print('INVALID CHOICE.')
                    elif your == 2:
                        print('\n--- ASSIGNMENT OPERATOR PRACTICE ---')
                        num = int(input('\nEnter a number: '))
                        print('\nOriginal value:', num)
                        num += 5
                        print('After adding 5:', num )
                        num -= 2
                        print('After subtracting 2:', num )
                        num *= 2
                        print('After multiplying by 2:', num)
                    elif your == 3:
                        print('\n--- RELATIONAL OPERATOR PRACTICE ---')
                        ber1 = eval(input('Enter your first number: '))
                        ber2 = eval(input('Enter your second numbber: '))
                        print('\nEqual:', ber1 == ber2)
                        print('Not Equal:', ber1 != ber2)
                        print('Greater Than:', ber1 > ber2)
                        print('Less Than:', ber1 < ber2)
                    elif your == 4:
                        print('\n--- LOGICAL OPERATOR PRACTICE ---')
                        age = int(input('Enter your age: '))
                        print('\nADD:', age >= 18 and age <= 25)
                        print('OR:', age < 18 or age > 25)
                        print('NOT:', not (age >= 18))
                    elif your == 0:
                        print('\n--- RETURN TO SUBMENU ---')
                        break
                    else:
                        print('INVALID INPUT. Please select from the given options.')
                        continue
                    con = input('\nDo you want to continue? (yes/no):  ').title()
                    if con == 'Yes':
                        continue
                    else: 
                        print('OKAY, SEE YOU NEXT TIME!!')
                        exit()
            elif cocoa == 0:
                print('\n--- RETURN TO MAIN MENU ---')
                break
            else:
                print('INVALID INPUT. Please select from the given option.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
                            
    elif pick == 5:
        print('\n----- CONDITIONALS -----')
        while pick == 5:
            print('\n----- S U B M E N U -----')
            print('[1] DEFINITION ')
            print('[2] IF STATEMENT ')
            print('[3] IF-ELSE STATEMENT ')
            print('[4] IF-ELIF-ELSE STATEMENT ')
            print('[5] NESTED IF STATEMENT ')
            print('[6] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU')
            cloud = int(input('\nWhat would you like to explore? ^-^ : '))
            if cloud == 1:
                print('\n--- DEFINITION ---')
                print('Conditional statements allow Python to make decisions based on whether a condition is True or False')
            elif cloud == 2:
                print('\n--- IF STATEMENT ---')
                print('Executes a block of cod when a condition is True.')
                print('\n--- EXAMPLE ---\nage = 18\nif age >= 18:\n\tprint(\"You are an Adult\")')
                print('\n--- OUTPUT ---\nYou are an Adult')
            elif cloud == 3:
                print('\n--- IF-ELSE STATEMENT ---')
                print('Checks a condition and chooses between teo possible results.')
                print('\n--- EXAMPLE ---\nage = 16\nif age >= 18:\n\tprint(\"You are an adult.\")\nelse:\n\tprint(\"You are a minor.\")')
                print('\n--- OUTPUT ---\nYou are a minor.')
            elif cloud == 4:
                print('\n--- IF-ELIF-ELSE STATEMENT ---')
                print('Checks multiple conditions and executes the code that matches.')
                print('\n--- EXAMPLE ---\ngrade = 90\nif grade >= 90:\n\tprint(\"Excellent!\")\nelif grade >= 80:\n\tprint(\"Very Good!\")\nelse:\n\tprint(\"Keep Practicing!\")')
                print('\n--- OUTPUT ---\nExcellent!')
            elif cloud == 5:
                print('\n--- NESTED IF STATEMENT ---')
                print('An if statement placed inside another if statement.')
                print('\n--- EXAMPLE ---\nage = 20\nhas_id = True\nif age >= 18:\n\tif has_id == \"True\":\n\t\tprint(\"You can enter.\")')
                print('\n--- OUTPUT ---\nYou can enter.')
            elif cloud == 6:
                print('\n--- TRY IT YOURSELF ---')
                age = int(input('Enter your age: '))
                print('if age >= 18:\n\tprint(\'You are an Adult!\')\nelse:\n\tprint(\'You are a Minor!\')')
                print('\n--- OUTPUT ---')
                if age >= 18:
                    print('You are an Adult!')
                else:
                    print('You are a Minor!')
            elif cloud == 0:
                print('\n--- RETURN TO MAIN MENU')
                break
            else:
                print('INVALID INPUT. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
                            
    elif pick == 6:
        print('\n----- LOOPS -----')
        while pick == 6:
            print('\n----- S U B M E N U -----')
            print('[1] DEFINITION ')
            print('[2] FOR LOOP ')
            print('[3] WHILE LOOP ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')
            lock = int(input('\nWhat would you like to explore? ^-^ : '))
            if lock == 1:
                print('\n--- DEFINITION ---')
                print('Loops are used to repeat a block of code multiple times.')
            elif lock == 2:
                print('\n--- FOR LOOP ---')
                print('Repeats code for specific number of times or through a sequence.')
                print('\nEXAMPLE: \nfor x in range(5):\n\tprint(x)\n\nOUTPUT: \n0\n1\n2\n3\n4')
            elif lock == 3:
                print('\n--- WHILE LOOP ---\nRepeats code as long as a condition is True.')
                print('\nEXAMPLE: \nx = 1\n\nwhile x <= 5:\n\tprint(x)\n\tx += 1')
                print('\nOUTPUT: \n1\n2\n3\n4\n5')
            elif lock == 4:
                while lock == 4:
                    print('\n--- TRY IT YOURSELF ---')
                    print('[1] FOR LOOP ')
                    print('[2] WHILE LOOP ')
                    print('[0] RETURN TO SUBMENU ')
                    page = int(input('\nWhat would you like to try first?: '))
                    if page == 1:
                        print('\n--- FOR LOOP ---')
                        bilang = int(input('\nEnter a number: '))
                        print('for x in range(1,11):\n\tprint(bilang, \'x\', x, \'=\', bilang * x)')
                        print('\n--- OUTPUT ---\nMultiplication Table ')
                        for x in range(1,11):
                            print(bilang, 'x', x, '=', bilang * x)
                    elif page == 2:
                        print('\n--- WHILE LOOP ---')
                        count = int(input('\nEnter a starting number: '))
                        print('while count >= 1:\n\tprint(count)\n\tcount-= 1')
                        print('\n--- OUTPUT ---\nCountdown')
                        while count >= 1:
                            print(count)
                            count -= 1
                    elif page == 0:
                        print('\n--- RETURN TO SUBMENU ---')
                        break
                    else:
                        print('INVALID INPUT. Please select from the given options.') 
                        continue
                     
                    con = input('\nDo you want to continue? (yes/no):  ').title()
                    if con == 'Yes':
                        continue
                    else: 
                        print('OKAY, SEE YOU NEXT TIME!!')
                        exit()              
            elif lock == 0:
                print('\n--- RETURN TO MAIN MENU ---')
                break
            else:
                print('INVALID INPUT. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
                
    elif pick == 7:
        print('\n--- LISTS ---') 
        while pick == 7:
            print('\n----- S U B M E N U -----')
            print('[1] DEFINITION ')
            print('[2] LIST METHODS ')
            print('[3] EXAMPLE (ACTIVITY) ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')
            web = int(input('\nWhat would you like to explore? ^-^ : '))   
            if web == 1:
                print('\n--- DEFINITION ---\nA collection of items stored in a single variable. It can contain different data types and is written using square brackets[]')
            elif web == 2:
                print('\n--- LIST METHODS --- \nList methods are built-in functions used to add, remove, arrange, and modify items in a list.')
                print('\nMETHOD\t\t\t\tFUNCTION')
                print('append()\t\t\tAdds an item at the end.\ninsert()\t\t\tAdds item at a specific position.\nremove()\t\t\tRemoves a specific item.\npop()\t\t\t\tRemoves an item using its index.')
                print('sort()\t\t\t\tArranges items in order.\nreverse()\t\t\tReverses the order of items.\nclear()\t\t\t\tRemoves all items.')
            elif web == 3:
                print('\n--- EXAMPLE (ACTIVITY) --- ')
            elif web == 4:
                print('\n--- TRY IT YOURSELF --- ')
                fruits = ['Apple', 'Banana', 'Mango']
                print('\nOriginal Lists:', fruits)
                print('\nChoose an operation: ')
                print('1 Add a Fruit ')
                print('2 Remove a Fruit ')
                print('3 Display Fruit Lists ')
                caps = int(input('\nEnter a chosen operation: '))
                if caps == 1:
                    new_fruit = input('Enter a fruit to add: ')
                    fruits.append(new_fruit)
                    print('\nUpdated Lists: ', fruits)
                elif caps == 2:
                    remove_fruit = input('Enter a fruit to remove: ')
                    if remove_fruit in fruits:
                        fruits.remove(remove_fruit)
                        print('\nUpdated Lists: ', fruits)
                    else:
                        print('\nFruit not found!')
                elif caps == 3: 
                    print('\nYour Fruit Lists: ')
                    for fruit in fruits:
                        print(fruit)     
                else:
                    print('Invalid choice!')           
            elif web == 0:
                print('\n--- RETURN TO MAIN MENU --- ')
                break
            else: 
                print('INVALID INPUT. Please select from the given options. ')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit() 
                
    elif pick == 8:
        print('\n--- FUNCTIONS ---')
        while pick == 8:
            print('\n----- S U B M E N U -----')
            print('[1] DEFINITION ')
            print('[2] EXAMPLE (ACTIVITY) ')
            print('[3] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')     
            fine = int(input('\nWhat would you like to explore? ^-^ : '))
            if fine == 1:
                print('\n--- DEFINITION ---\nA reusable block of code designed to perform a specific task. It helps organize code and avoid repeating the same instructions.')
            elif fine == 2:
                print('\n--- EXAMPLE (ACTIVITY)')
            elif fine == 3:
                print('\n--- TRY IT YOURSELF ---')
                print('def greet(name):\n\tprint(\'Hello,\', name + \'!\')\n\tprint(\'Welcome to Python Functions!\')')
                def greet(name):
                    print('\nHello,', name + '!')
                    print('Welcome to Python Functions!')
                user = input('Enter your name: ')
                greet(user)    
            elif fine == 0:
                print('\n--- RETURN TO MAIN MENU ---')
                break
            else:     
                print('INVALID INPUT. Please select from the given options.')
                continue
            
            con = input('\nDo you want to continue? (yes/no):  ').title()
            if con == 'Yes':
                continue
            else: 
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
    
    elif pick == 0:
        print('\nThank you for learning Python with me! ^-^')
        break 
    else:
        print('INVALID INPUT. Please select from the given options.')
    continue
        