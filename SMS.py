def add_student():
    id = int(input('Enter Student ID: '))
    name = input('Enter Student Name: ')
    branch = input('Enter Student Branch: ')
    age = int(input('Enter Student age: '))
    place = input('Enter Student Place: ')

    with open('Students.txt','r') as f:
        data = f.readlines()
    for line in data:
        details = line.split(',')
        stu_id = details[0]
        if stu_id == id:
            print('Student with this ID Already Exist..!')
            return
    with open('Students.txt','a') as f:
        f.write(f'{id},{name},{branch},{age},{place}\n')
        print('Student Added Successfully..!')

def delete_student():
    with open('Students.txt','r') as f:
        data = f.readlines()
        if len(data) == 0:
            print('No Students Available')
            return
    id = int(input('Enter Student ID: '))
    with open('Students.txt','r') as f:
        data = f.readlines()
    is_found = False
    with open('Students.txt','w') as f:
        for line in data:
            details = line.split(',')
            stu_id = details[0]
            if stu_id != id:
                f.write(line)
            else:
                is_found = True
        if is_found:
            print('Student Delete Successfully..!')
        else:
            print('Student Not Found..!')

def update_student():
    with open('Students.txt','r') as f:
        data = f.readlines()
        if len(data) == 0:
            print('No Students Available')
            return
    id = int(input('Enter Student ID: '))
    with open('Students.txt','r') as f:
        data = f.readlines()

    is_found = False
    with open('Students.txt','w') as f:
        for line in data:
            details = line.split(',')
            stu_id = int(details[0])
            if stu_id == id:
                is_found = True
                while True:
                    print('\n1) Update Student Name')
                    print('2) Update Student Branch')
                    print('3) Update Student Age')
                    print('4) Update Student Place')
                    print('5) Update All Student Details')
                    print('6) Exit')

                    choice = int(input('Enter Your Choice'))
                    match choice:

                        case 1: 
                            name = input('Enter New Name: ')
                            f.write(f'{details[0]},{name},{details[2]},{details[3]},{details[4]}')
                        case 2:
                            branch = input('Enter New Branch: ')
                            f.write(f'{details[0]},{details[1]},{branch},{details[3]},{details[4]}')
                        case 3:
                            age = int(input('Enter New Age: '))
                            f.write(f'{details[0]},{details[1]},{details[2]},{age},{details[4]}')
                        case 4:
                            place = input('Enter New Place: ')
                            f.write(f'{details[0]},{details[1]},{details[2]},{details[3]},{place}')
                        case 5:
                            name = input('Enter New Name: ')
                            branch = input('Enter New Branch: ')
                            age = int(input('Enter New Age: '))
                            place = input('Enter New Place: ')
                            f.write(f'{details[0]},{name},{branch},{age},{place}')
                        case 6:
                            print('Thank You, Visite again..!')
                        case _:
                            print('Invalid Choice, Try Again')

            else:
                f.write(line)
        if not is_found:
            print('Student Not Found')
def search_student():
    with open('Student.txt','r') as f:
            data = f.readlines()
            if len(data) == 0:
                print('No Students Available')
                return
    id = int(input('Enter Student ID: '))
    with open('Students.txt','r') as f:
        data = f.readlines()
    for line in data:
        details = line.strip().split(',')
        stu_id = int(details[0])
        if stu_id == id:
            print('--------------------------------------------')
            print('|ID |NAME      |BRANCH    |AGE  |PLACE     |')
            print('--------------------------------------------')
            print(f'|{details[0] + " " * (3 - len(details[0]))}|{details[1] + " " * (10 - len(details[1]))}|{details[2] + " " * (10 - len(details[2]))}|{details[3] + " " * (5 - len(details[3]))}|{details[4] + " " * (10 - len(details[4]))}|')
            #print(f'|{details[0]+' '(3-len(details[0]))}|{details[1]+' '(10-len(details[1]))}|{details[2]+' '(10-len(details[2]))}|{details[3]+' '(5-len(details[3]))}|{details[4]+' '(10-len(details[4]))}|')
            print('--------------------------------------------')
            return
    print('Student Not Found!')

def view_all_students():
    with open('Students.txt','r') as f:
        data = f.readlines()
        if len(data) == 0:
            print('No Students Available')
            return
    with open('Students.txt','r') as f:
        data = f.readlines()
    print('--------------------------------------------')
    print('|ID |NAME      |BRANCH    |AGE  |PLACE     |')
    print('--------------------------------------------')            
    for line in data:
        details = line.strip().split(',')
        print(f'|{details[0] + " " * (3 - len(details[0]))}|{details[1] + " " * (10 - len(details[1]))}|{details[2] + " " * (10 - len(details[2]))}|{details[3] + " " * (5 - len(details[3]))}|{details[4] + " " * (10 - len(details[4]))}|')

        #print(f'|{details[0]+' '(3-len(details[0]))}|{details[1]+' '(10-len(details[1]))}|{details[2]+' '(10-len(details[2]))}|{details[3]+' '(5-len(details[3]))}|{details[4]+' '(10-len(details[4]))}|')
    print('--------------------------------------------')            

print('<======= WELCOME TO STUDENT MANAGEMENT SYSTEM =======>')

while True:
    print('\n1) TO ADD STUDENT')
    print('2) TO DELETE STUDENT')
    print('3) TO UPDATE STUDENT')
    print('4) SEARCH STUDENT')
    print('5) TO VIEW ALL STUDENTS')
    print('6) EXIT')

    choice = int(input('Enter your choice: '))
    match choice:
        case 1: add_student()
        case 2: delete_student()
        case 3: update_student()
        case 4: search_student()
        case 5: view_all_students()
        case 6: 
            print('Thank you, Visit again!')
            break
        case _: print('Invalid Choice, Try again..!')
       
add_student()
delete_student()
update_student()
search_student()
view_all_students()