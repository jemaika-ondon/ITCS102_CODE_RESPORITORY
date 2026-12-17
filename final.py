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
    print('1  Print Statements')
    print('2  Variables')
    print('3  Operators')
    print('4  Conditional')
    print('5  Loops')
    print('6  Lists')
    print('7  Function')
    print('0  --EXIT--')
    pick = int(input('\nPick Which You Want to Learn --  '))
    
    if pick == 1:
        print("\nPrint Statements!!\n")
        while pick == 1:
            print('\n ----- S U B M E N U -----\n')
            print('[1] DESCRIPTION ')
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
                print('\nlets practice')
            elif choose == 0:
                print('\n--- RETURN TO MAIN MENU ---\n')
                break
            else:
                print('Invalid input. Please select from the given options.')
                continue

            con = input("\nDo you want to continue? (yes/no) __ ") .title()
            if con == 'Yes':
                continue
            else:
                print('OKAY, SEE YOU NEXT TIME!!')
                exit()
          
    elif pick == 2:
        print('\nVariables!!\n')
        while pick == 2:
            print('\n ----- S U B M E N U -----\n')
            print('[1] DESCRIPTION ')
            print('[2] DIFFERENT DATA TYPES ')
            print('[3] USER INPUT EXAMPLE ')
            print('[4] EXAMPLE (ACTIVITY) ')
            print('[5] TRY IT YOURSELF ')
            print('[0] RETURN TO MAIN MENU')
            choose = int(input('\nWhat would you like to explore? ^-^ : '))
            if choose ==1:
                print('\nDESCRIPTION:\nUsed to store and manage data or information in a program.')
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
            elif choose == 3:
                print('\nUSER INPUT\n-Allows the user to enter information or answer into the program using \"input()\"\nEXAMPLE:\nname = input("Enter your name: )')
            elif choose == 4:
                print('example')
            elif choose == 5:
                print('\n--- TRY IT YOURSELF ---\n')
                print('Enter a value and identify its data type.')
                value = input('Enter something: ')
                if value.isdigit():
                    print('DATA TYPE: Integer')
                elif value.replace(".","",1).isdigit():
                    print('DATA TYPE: Float')
                elif value.lower() == "true" or value.lower() == "false":
                    print('DATA TYPE: Boolean')
                else:
                    print('DATA TYPE: String')
            elif choose == 0:
                print('\n--- RETURN TO MAIN MENU ---\n')
                break
            else:
                print('INVALID INPUT. Please select from the given options.')
                continue
    elif pick == 3:
        print('operators')
    elif pick == 4:
        print('conditionlas')
    elif pick == 5:
        print('loops')
    elif pick == 6:
        print('lists')
    elif pick == 7:
        print('function')   
    elif pick == 0:
        print('awwwtss gege')
        break 
    else:
        print('invalid number letuce ka')
    continue