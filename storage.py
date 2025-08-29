from student import Student
import os # we track , create , manage and check the file 
import pickle 
file_name="student.txt"
def save_student(s):
    students=[]
    if os.path.exists(file_name) : # check if file is present or not 
        with open(file_name,"rb") as f:                     
            students = pickle.load(f)
    students.append(s)
    with open(file_name,"wb") as f:
        pickle.dump(students,f)
s1= Student("alice",20)
s2= Student("john",22)
save_student(s1)
save_student(s2)
def load_students():
    if os.path.exists(file_name):
        with open(file_name, "rb") as f:
            students = pickle.load(f)
            return students   # ✅ return actual Student objects
    else:
        return []

print(load_students())

def count_students():
    if os.path.exists(file_name) :
        with open(file_name, "rb") as f:
            students = pickle.load(f)
        return len(students)
    return 0

def search_student_name(name, return_obj=False):
    if os.path.exists(file_name):
        with open(file_name,"rb") as f:
            students = pickle.load(f)
        found = [st for st in students if st.name.lower() == name.lower()]
        if found:
            if return_obj:
                return found[0]
            else:
                print("Found:", found[0])
                return found[0]
    return None

