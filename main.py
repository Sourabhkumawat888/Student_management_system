from student import Student 
import os 
import pickle 
from storage import save_student, load_students
def menu():
    while True:
            print('''
1.Press 1 for data enrty
2.Press 2 for Display
3.Press 3 for Count total Students
4.Press 4 for Search Name of student 
3.Press 5 for exit''')
            choice =input("Enter your choice")
            if choice=="1":
                name=input("Enter Name of student")
                age=input("Enter age of student")
                s1=Student(name,age)
                save_student(s1)
            elif choice=="2":
                load_students()
            elif choice == "3":
                from storage import count_students
                print("Total Students:", count_students())
            elif choice == "4":
                from storage import search_student_name
                name = input("Enter name to search: ")
                search_student_name(name)
            else:
                break 
if __name__ == "__main__":
    menu()

        

        
