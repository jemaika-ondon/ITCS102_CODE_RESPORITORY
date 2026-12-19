# final project
# menu
# python fundametal learning program
print('\n------- WELCOME TO PYTHON FUNDAMENTAL LEARNING PROGRAM -------\n')

name = input("Enter your name: ") .title()
print(f"\nLet's Learn With Me!! {name}")

response = input('\nDo you want to learn python programming?(yes/no) __ ') .title()

if response == 'Yes':
    print(f'\nWelcome to Python Programming Learning Program {name}!!')
else:
    print(f'\nAlright, {name}. Maybe next time!')
    
while response == 'Yes':
    print('\n ---------- M E N U ----------\n')
    print('[1]  PRINT STATEMENTS')
    print('[2]  VARIABLES')
    print('[3]  ESCAPE SEQUENCE')
    print('[4]  OPERATORS')
    print('[5]  CONDITIONAL')
    print('[6]  LOOPS')
    print('[7]  LISTS')
    print('[8]  FUNCTION')
    print('[0]  --EXIT--')
    pick = int(input('\nPick Which You Want to Learn --  '))
    
    if pick == 1:
        print("\n--- PRINT STATEMENTS ---\n")
        while pick == 1:
            print('\n---------- ***** ----------')
            print('\n ----- S U B M E N U -----\n')
            print('[1] DEFINITION ')
            print('[2] EXAMPLE (ACTIVITY)')
            print('[3] CODE STUCTURE ')
            print('[4] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU ')
            print('\n---------- ***** ----------')
            choose = int(input('\nWhat would you like to explore? ^-^ : '))
            if choose == 1:
                print('\nPrint Statements are used to show information on the screen. They let your Python program display text, numbers, or results to the user.\nIn simple term: A print statement tells the computer, \"Display this on the screen.\"')
            elif choose == 2:
                print('\nEXAMPLE\n')
                print('print(\"Hello World\")\nOUTPUT:\nHello World')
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
                print('\n--- EXAMPLE (ACTIVITY)')
                print('\n# integer variable\nmyFamily=4\nmySubject= 7\nmyAge= 18\n\n# float variable\nmyHeight= 153.5\nmyTemperature= 37.66')
                print('\n# string variable\nname = \"Jemaika Mae Ondon\"\nemail = \"delusiona67@gmail.com\"\nbirthplace = \"LucenaCity\"\nmyStudentID = \"026A-10000\"\n\n# bolean variable\nisSingle= True\nisSleepDeprived= True\nisOldest= False')
                print('\nprint(\"My name is\", name)\nprint(\"My student Id is\" ,myStudentID)\nprint(\"Im\" ,myAge, \"years old\")\nprint(\"Im born in\" ,birthplace)\nprint(\"I have\" ,mySubject, \"subject\")')
                print('\n-- OUTPUT --\nMy name is Jemaika Mae Ondon\nMy student Id is 026A-10000\nIm 18 years old\nIm born in LucenaCity\nI have 7 subject')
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
            print('[4] EXAMPLE (CODE CHALLENGE)')
            print('[5] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU')
            potato = int(input('\nWhat would you like to explore? ^-^ : '))
            if potato == 1:
                print('\n--- DESFINITION ---')
                print('Special characters used to control text is diplayed in Pyhton, such as adding new lines, spaces, or symbols.')
            elif potato == 2:
                print('\n--- TYPES OF ESCAPE SEQUENCE ---')
                print('\nNEW LINE (\\n) -- Moves text to a new line.')
                print('TAB (\\t) -- Adds extra space between text.')
                print('BACKLASH (\\\\) -- Displays a blackslash.')
                print("SINGLE QUOTE (\\') -- Displays a single quatation mark.")
                print('DOUBLE QUOTE (\\") -- Displays a double quatation mark.')
                print('CARRIAGE RETURN (\\r) -- Moves the cursor to the beginning of the line.')
                print('BACKSPACE (\\b) -- Moves the cursor one space backward.')
            elif potato == 3:
                print('\n--- EXAMPLE (ACTIVITY) ---')
                print('\nmotto = \"\\t\\t\\t\\"Do it for you not for them.\\"\\n\\t\\t\\tSee good in all things\"\nprint(motto)')
                print('\n-- OUTPUT --')
                motto = "\t\t\t\"Do it for you not for them.\"\n\t\t\tSee good in all things"
                print(motto)
            elif potato == 4:
                print('\n--- EXAMPLE (CODE CHALLENGE) ---')
                print('hakdog = \"\\n\"\nd1 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\\t*\"\nd2 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t*\"\nd3 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t*\"\nd4 = \"\\n\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t*\"\nd5 = \"\\n\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"')
                print('d6 = \"\\n\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\nd7 = \"\\n\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\nd8 = \"\\n\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\nd9 = \"\\n\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\nd0 = \"\\n\\t*\\t\\t\\t\\t\\t\\t\\t\\t      Hi! My name is\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"')
                print('di1 = \"\\n\\t*\\t\\t\\t\\t\\t\\t\\t\\t      \\"Jemaika Mae\\"\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\ndi2 = \"\\n\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\ndi3 = \"\\n\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\ndi4 = \"\\n\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"')
                print('di5 = \"\\n\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\ndi6 = \"\\n\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t\\t\\t*\"\ndi7 = \"\\n\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t\\t\\t*\"\ndi8 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t\\t\\t*\"\ndi9 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t\\t*\\t\\t\\t*\"\ndi0 = \"\\n\\t\\t\\t\\t\\t\\t\\t\\t\\t\\t*\\t*\"')
                print('print(hakdog, d1, d2, d3, d4, d5, d6, d7, d8, d9, d0, di1, di2, di3, di4, di5, di6, di7, di8, di9, di0)')
                print('\n-- OUTPUT --')
                hakdog = "\n"
                d1 = "\n\t\t\t\t\t\t\t\t\t\t*\t*"
                d2 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t*"
                d3 = "\n\t\t\t\t\t\t\t\t*\t\t\t\t\t*"
                d4 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t*"
                d5 = "\n\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t*"
                d6 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t*"
                d7 = "\n\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                d8 = "\n\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                d9 = "\n\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                d0 = "\n\t*\t\t\t\t\t\t\t\t      Hi! My name is\t\t\t\t\t\t\t\t\t*"
                di1 = "\n\t*\t\t\t\t\t\t\t\t      \"Jemaika Mae\"\t\t\t\t\t\t\t\t\t*"
                di2 = "\n\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                di3 = "\n\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                di4 = "\n\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t*"
                di5 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t*"
                di6 = "\n\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t*"
                di7 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t*"
                di8 = "\n\t\t\t\t\t\t\t\t*\t\t\t\t\t*"
                di9 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t*"
                di0 = "\n\t\t\t\t\t\t\t\t\t\t*\t*"
                print(hakdog, d1, d2, d3, d4, d5, d6, d7, d8, d9, d0, di1, di2, di3, di4, di5, di6, di7, di8, di9, di0)
            elif potato == 5:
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
            print('[3] EXAMPLE (CODE CHALLENGE)')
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
                        print('+\t\t\tAddition\t\t\t5 + 3 = 8\n-\t\t\tSubtraction\t\t\t5 - 3 =2\n*\t\t\tMultiplication\t\t\t5 * 3 = 15\n/\t\t\tDivision\t\t\t6 / 3 = 2\n%\t\t\tModulus\t\t\t\t5 % 2 = 1\n**\t\t\tExponentiation\t\t\t2 ** 3 = 8\n//\t\t\tFloor Division\t\t\t7 // 2 = 3 ')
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
                print('\n--- EXAMPLE (CODE CHALLENGE)')
                money = int(input('Enter amount --> '))
                print('\nmoney = int(input(\'Enter amount --> \'))\nk = money//1000\nmoney = money % 1000\nfive_h = money//500\nmoney = money % 500\ntwo_h = money//200\nmoney = money % 200\none_h = money//100')
                print('money = money % 100\nfives = money//50 \nmoney = money % 50\ntwos = money//20\nmoney = money % 20\nten = money//10\nmoney = money % 10\nfive = money//5\nmoney = money % 5\none = money//1\nmoney = money % 1')
                print('\nprint(\"\\n\\t\\t\\tMoney to Deposit -->\",money)\nprint(\"\\n\\t\\t\\t1000 -\",k)\nprint(\"\\t\\t\\t500 -\",five_h)\nprint(\"\\t\t\\t200 -\",two_h)\nprint(\"\\t\\t\\t100 -\",one_h)')
                print('print(\"\\t\\t\\t50 -\",fives)\nprint(\"\\t\\t\\t20 -\",twos)\nprint(\"\\t\\t\\t10 -\",ten)\nprint(\"\\t\\t\\t5 -\",five)\nprint(\"\\t\\t\\t1 -\",one)')
                print('\n-- OUTPUT -- ')
                k = money//1000
                money = money % 1000
                five_h = money//500
                money = money % 500
                two_h = money//200
                money = money % 200
                one_h = money//100
                money = money % 100
                fives = money//50 
                money = money % 50
                twos = money//20
                money = money % 20
                ten = money//10
                money = money % 10
                five = money//5
                money = money % 5
                one = money//1
                money = money % 1

                print("\n\t\t\tMoney to Deposit -->",money)
                print("\n\t\t\t1000 -",k)
                print("\t\t\t500 -",five_h)
                print("\t\t\t200 -",two_h)
                print("\t\t\t100 -",one_h)
                print("\t\t\t50 -",fives)
                print("\t\t\t20 -",twos)
                print("\t\t\t10 -",ten)
                print("\t\t\t5 -",five)
                print("\t\t\t1 -",one)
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
                        print('\nAND:', age >= 18 and age <= 25)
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
            print('[6] EXAMPLE (CODE CHALLENGE)')
            print('[7] TRY IT YOURSELF ')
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
                print('\n--- EXAMPLE (CODE CHALLENGE)')
                print('\nsender_name = input(\'Enter Your NAME: \')\ntype_of_item = input(\'Enter Your ITEM: \')\nis_Fragile = eval(input(\'Is the item FRAGILE? (True/False): \')) \nweight = eval(input(\'How much does it WEIGHT? (kg): \'))')
                print('distance = eval(input(\'How far is the DESTINATION? (km): \'))\nis_express = eval(input(\'Do you want EXPRESS delivery? (True/False): \')) \nis_international = eval(input(\'Is this an INTERNATIONAL delivery? (True/False): \')) ')
                sender_name = input('\nEnter Your NAME: ')
                type_of_item = input('Enter Your ITEM: ')
                is_Fragile = eval(input('Is the item FRAGILE? (True/False): ')) 
                weight = eval(input('How much does it WEIGHT? (kg): '))
                distance = eval(input('How far is the DESTINATION? (km): '))
                is_express = eval(input('Do you want EXPRESS delivery? (True/False): ')) 
                is_international = eval(input('Is this an INTERNATIONAL delivery? (True/False): ')) 
                base_cost = (weight * 2.50) + (distance * 0.15)
                print('\nbase_cost = (weight * 2.50) + (distance * 0.15)')
                print('\nif weight <= 2 and distance <= 100 and is_express == False and is_international == False :\n\tprint(\'Congratulations you got FREE SHIPPING!!\')\nelif is_international and is_express == True:\n\ttotal = (base_cost * 1.40) + 50\n\tprint(\'International Express Fee:$\',total)')
                print('elif is_express == True or (is_international == True and weight > 20):\n\ttotal = (base_cost * 1.20) + 25\n\tprint(\'Express or Heavy International Fee:$ \',total)\nelif weight > 30 or distance > 1000:\n\ttotal = base_cost + 30 \n\tprint(\'Oversized Fee:$\',total)\nelse:\n\ttotal = base_cost\n\tprint(\'Standard Rate:$\',total)')
                print('\n-- OUTPUT --')
                if weight <= 2 and distance <= 100 and is_express == False and is_international == False :
                    print('Congratulations you got FREE SHIPPING!!')
                elif is_international and is_express == True:
                    total = (base_cost * 1.40) + 50
                    print('International Express Fee:$',total)
                elif is_express == True or (is_international == True and weight > 20):
                    total = (base_cost * 1.20) + 25
                    print('Express or Heavy International Fee:$ ',total)
                elif weight > 30 or distance > 1000:
                    total = base_cost + 30 
                    print('Oversized Fee:$',total)
                else:
                    total = base_cost
                    print('Standard Rate:$',total)
            elif cloud == 7:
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
                print('fruit_basket = []\nfruit_basket = [\'saging\', \'ubas\', \'santol\', \'apple\', \'sharmaine\', \'sinigwelas\', \'sampalok\', \'mango\']\nprint(fruit_basket)')
                print('\n# list \nfruit_basket.append(\'avocado\')\nfruit_basket.append(\'dragon fruit\')\nfruit_basket.append(\'watermelon\')\nfruit_basket.append(\'papaya\')\nfruit_basket.append(\'strawberry\')\nprint(fruit_basket)\nfruit_basket.insert(1, \'pineapple\')\nprint(fruit_basket)')
                print('\n# removal or deletion of items within a list\nfruit_basket.pop()\nfruit_basket.pop()\nfruit_basket.pop()\nprint(fruit_basket)\nfruit_basket.remove(\'sampalok\')\nprint(fruit_basket)')
                print('\n#list slicing\nprint(fruit_basket[6])\nprint(fruit_basket[0])\nprint(fruit_basket[-1])\nprint(fruit_basket[0 : 5])')
                print('\n-- OUTPUT --')
                fruit_basket = []

                fruit_basket = ['saging', 'ubas', 'santol', 'apple', 'sharmaine', 'sinigwelas', 'sampalok', 'mango']
                print(fruit_basket)

                # list 
                fruit_basket.append('avocado')
                fruit_basket.append('dragon fruit')
                fruit_basket.append('watermelon')
                fruit_basket.append('papaya')
                fruit_basket.append('strawberry')
                print(fruit_basket)
                fruit_basket.insert(1, 'pineapple')
                print(fruit_basket)

                # removal or deletion of items within a list
                fruit_basket.pop()
                fruit_basket.pop()
                fruit_basket.pop()
                print(fruit_basket)
                fruit_basket.remove('sampalok')
                print(fruit_basket)

                #list slicing
                print(fruit_basket[6])
                print(fruit_basket[0])
                print(fruit_basket[-1])
                print(fruit_basket[0 : 5])
                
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
                print('\n--- EXAMPLE (ACTIVITY) ---')
                print('\ndef taga_triangle(number):\n\tfor x in range(number, 0, -1):\n\t\tfor y in range(1, x + 1):\n\t\t\tprint(\'*\', end=(\' \'))\n\t\tprint()')
                print('\ndef sum(x, y):\n\treturn x + y') 
                print('\ndef box(size):\n\tfor x in range(size + 1):\n\t\tfor y in range(size + 1):\n\t\t\tif y == 0 or x == 0 or x == size or y == size:\n\t\t\t\tprint(\'*\', end=\' \')\n\t\t\telse:\n\t\t\t\tprint(\' \', end=\' \')\n\t\tprint()')
                print('\ndef my_factorial(number):\n\tfact = 1\n\tfor x in range(number, 0, -1):\n\t\tfact *= x\n\treturn fact')
                print('\ntaga_triangle(9)\ntaga_triangle(7)\ntaga_triangle(12)\ntaga_triangle(5)\n\nprint(sum(30, 2))\nprint(sum(14, 3) * 100)\n\nbox(5)\nbox(20)\n\nprint(my_factorial(4))')
                print('\n-- OUTPUT --')
                def taga_triangle(number):
                    for x in range(number, 0, -1):
                        for y in range(1, x + 1):
                            print('*', end=(' '))
                        print()

                def sum(x, y):
                    return x + y 

                def box(size):
                    for x in range(size + 1):
                        for y in range(size + 1):
                            if y == 0 or x == 0 or x == size or y == size:
                                print('*', end=' ')
                            else:
                                print(' ', end=' ')
                        print()

                def my_factorial(number):
                    fact = 1
                    for x in range(number, 0, -1):
                        fact *= x
                    return fact

                taga_triangle(9)
                taga_triangle(7)
                taga_triangle(12)
                taga_triangle(5)

                print(sum(30, 2))
                print(sum(14, 3) * 100)

                box(5)
                box(20)

                print(my_factorial(4))
                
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
        