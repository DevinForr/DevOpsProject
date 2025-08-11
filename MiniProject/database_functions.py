import pymysql
from . import views
from django.shortcuts import redirect

def set_program_info():
    program_info = {
        "cloud": 1,
        "ai": 2,
        "its": 3,
        "acct": 4
    }
    return program_info

def get_student_info(request):
    try:
        student_info = {}
        firstname = str(request.POST.get("first_name"))
        if firstname != "":
            student_info["first_name"] = firstname

        lastname = str(request.POST.get("last_name"))
        if lastname != "":
            student_info["last_name"] = lastname

        program_enrolled = str(request.POST.get("program"))
        if program_enrolled != "":
            student_info["program"] = program_enrolled

        email = str(request.POST.get("email"))
        if email != "":
            student_info["email"] = email
    except:
        pass

    return student_info

def get_instructor_info(request):
    try:
        instructor_info = {}
        firstname = str(request.POST.get("first_name"))
        if firstname != "":
            instructor_info["first_name"] = firstname

        lastname = str(request.POST.get("last_name"))
        if lastname != "":
            instructor_info["last_name"] = lastname

        department = str(request.POST.get("department"))
        if department != "":
            instructor_info["department"] = department

        email = str(request.POST.get("email"))
        if email != "":
            instructor_info["email"] = email
    except:
        pass

    return instructor_info

def get_block_info(request):
    try:
        block_info = {}
        block_name = str(request.POST.get("block_name"))
        if block_name != "":
            block_info["block_name"] = block_name

        first = str(request.POST.get("first_name"))
        firstname = str(request.POST.get("first_name"))
        if firstname != "":
            block_info["first_name"] = firstname

        lastname = str(request.POST.get("last_name"))
        if lastname != "":
            block_info["last_name"] = lastname

        
        program = str(request.POST.get("program"))
        if program != "":
            block_info["program"] = program
        
        
    except:
        pass

    return block_info

def get_course_info(request):
    try:
        course_info = {}
        course_name = str(request.POST.get("course_name"))
        if course_name != "":
            course_info["course_name"] = course_name

        course_code = str(request.POST.get("course_code"))
        if course_code != "":
            course_info["course_code"] = course_code
        
        start_time = str(request.POST.get("start_time"))
        if start_time != "":
            course_info["start_time"] = start_time
        end_time = str(request.POST.get("end_time"))
        if end_time != "":
            course_info["end_time"] = end_time
        day_of_week = str(request.POST.get("day_of_week"))
        if day_of_week != "":
            course_info["day_of_week"] = day_of_week

    except:
        pass

    return course_info

def enroll_student(request):
    print("enroll_student\n")
    if request.method == 'POST':
        student_info = get_student_info(request)
        insert_statement = "INSERT INTO students (FirstName, LastName, Email, ProgramID) VALUES (%s, %s, %s, %s)"
        programs = set_program_info()
        program = programs[student_info["program"]]
        data = (student_info["first_name"], student_info["last_name"], student_info["email"], program )
        my_db = pymysql.connect(host="172.21.176.1", user = "wsl_root", password = "password")     
        cursor = my_db.cursor()
        cursor.execute("USE appprog")
        cursor.execute(insert_statement, data)
        my_db.commit()
        select_block_statement = "SELECT * FROM BLOCKS WHERE COURSEID = %s"
        cursor.execute(select_block_statement, program)
        result = cursor.fetchall()
        cursor.close()
        my_db.close()
        return result

def enroll_instructor(request):
    print("enroll_instructor\n")
    if request.method == 'POST':
        instructor_info = get_instructor_info(request)
        insert_statement = "INSERT INTO instructors (FirstName, LastName, Department, Email) VALUES (%s, %s, %s, %s)"
        data = (instructor_info["first_name"], instructor_info["last_name"], instructor_info["department"], instructor_info["email"])
        my_db = pymysql.connect(host="172.21.176.1", user = "wsl_root", password = "password")     
        cursor = my_db.cursor()
        cursor.execute("USE appprog")
        cursor.execute(insert_statement, data)
        my_db.commit()
        cursor.close()
        my_db.close()

def get_instructor_id(first, last):
    print("get_instructor_id\n")
    if first != "" and last != "":
        try:
            select_statement = "SELECT InstructorID FROM instructors WHERE FirstName = %s AND LastName = %s"
            data = (first, last)
            my_db = pymysql.connect(host="172.21.176.1", user="wsl_root", password="password")
            cursor = my_db.cursor()
            cursor.execute("USE appprog")
            cursor.execute(select_statement, data)
            result = cursor.fetchone()
            cursor.close()
            my_db.close()
            if result:
                return result[0]  # Return the InstructorID
            else:
                return -1  # Return -1 if no result found
        except:
            return -1  # Return -1 if an error occurs



def create_block(request):
    block_info = get_block_info(request)
    instructor_id = get_instructor_id(block_info["first_name"], block_info["last_name"])
    if instructor_id == -1:
        return
    insert_statement = "INSERT INTO blocks (Name, InstructorID, ProgramID) VALUES (%s, %s, %s)"
    programs = set_program_info()
    program = programs[block_info["program"]]
    data = (block_info["block_name"], instructor_id, program)
    my_db = pymysql.connect(host="172.21.176.1", user = "wsl_root", password = "password")     
    cursor = my_db.cursor()
    cursor.execute("USE appprog")
    cursor.execute(insert_statement, data)
    my_db.commit()
    cursor.close()
    my_db.close()
    return redirect("instructor_home")

def get_course_id(course_name):
    print("get_course_id\n")
    if course_name != "":
        try:
            select_statement = "SELECT CourseID FROM courses WHERE CourseName = %s"
            data = (course_name)
            my_db = pymysql.connect(host="172.21.176.1", user="wsl_root", password="password")
            cursor = my_db.cursor()
            cursor.execute("USE appprog")
            cursor.execute(select_statement, data)
            result = cursor.fetchone()
            cursor.close()
            my_db.close()
            if result:
                return result[0]  # Return the CourseID
            else:
                return -1  # Return -1 if no result found
        except:
            return -1
            

def add_course_to_block(request):
    print("add_course_to_block\n")
    if request.method == 'POST':
        course_info = get_course_info(request)
        block_id = request.POST.get("block_id")
        insert_statement = "INSERT INTO courses (Name, Code) VALUES (%s, %s)"
        data = (course_info["course_name"], course_info["course_code"])
        course_id = get_course_id(course_info["course_name"])
        my_db = pymysql.connect(host="172.21.176.1", user = "wsl_root", password = "password")
        timesheet_insert_statement = "INSERT INTO blocktimesheets (StartTime, EndTime, DayOfWeek, CourseID, BlockID) VALUES (%s, %s, %s, %s, %s)"
        timesheet_data = (course_info["start_time"], course_info["end_time"], course_info["day_of_week"], course_id, block_id)
        cursor = my_db.cursor()
        cursor.execute("USE appprog")
        cursor.execute(insert_statement, data)
        my_db.commit()
        cursor.execute(timesheet_insert_statement, timesheet_data)
        my_db.commit()
        cursor.close()
        my_db.close()
        return redirect("instructor_home")
    else:
        print("Error: Not a POST request")
        return redirect("instructor_home")



    