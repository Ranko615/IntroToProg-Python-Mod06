# ------------------------------------------------------------------------------------------ #
# Title: Assignment06_Starter
# Desc: This assignment demonstrates using functions
# with structured error handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   <Your Name Here>,<Date>,<Activity>
# ------------------------------------------------------------------------------------------ #
import json
import _io  # Needed to try closing in the finally block


# Define the Data Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''

FILE_NAME: str = "Enrollments.json"

# Define the Data Variables and constants
student_first_name: str = ''  # Holds the first name of a student entered by the user.
student_last_name: str = ''  # Holds the last name of a student entered by the user.
course_name: str = ''  # Holds the name of a course entered by the user.
student_data: dict = {}  # one row of student data
students: list = []  # a table of student data
menu_choice: str = ''  # Hold the choice made by the user.
file = _io.TextIOWrapper  # Holds a reference to an opened file.

class FileProcessor:
    """
    A collection of processing layer functions that work with Json files

    ChangeLog: (Who, When, What)
    WJiang,12.8.2025,Created Class
    """
    @staticmethod
    def read_data_from_file(FILE_NAME: str, student_data: list):
        file = None
        try:
            file = open(FILE_NAME, "r")
            student_data = json.load(file)
            file.close()
        except Exception as e:
            IO.output_error_message(message = "There was an error reading the file.", error=e)
        finally:
            if file.closed == False:
                file.close()
        return student_data

    @staticmethod
    def write_data_to_file(FILE_NAME: str, student_data: list):
        file = None
        try:
            file = open(FILE_NAME, "w")
            json.dump(student_data, file, indent=4)
            file.close()
            IO.output_student_name_and_courses(student_data=student_data)
        except Exception as e:
            message = "There was an error writing the file."
            IO.output_error_message(message = message, error=e)
        finally:
            if file.closed == False:
                file.close()

class IO:
    @staticmethod
    def output_error_message(message: str, error: Exception = None):
        print(message, end="\n\n")
        if error is not None:
            print("- - Technical Error Message - -")
            print(error, error.__doc__, type(error), sep='\n')

    @staticmethod
    def output_menu(MENU: str):
        print()
        print(MENU)
        print()

    @staticmethod
    def input_menu_choice():
        choice = "0"
        try:
            choice = input("Enter your menu choice number: ")
            if choice not in ("1", "2", "3", "4"):  # Note these are strings
                raise Exception("Please choose only 1, 2, 3, or 4")
        except Exception as e:
            IO.output_error_message(e.__str__())  # Not passing the exception object to avoid the technical message
        return choice

    @staticmethod
    def output_student_name_and_courses(student_data: list):
        for student in student_data:
            print(f'Student {student["FirstName"]} {student["LastName"]} '
                  f'has registered for {student["CourseName"]}')

    @staticmethod
    def input_student_data(student_data: list):

        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should only contain letters.")
            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should only contain letters.")
            course_name = input("Please enter the name of the course: ")
            student = {"FirstName": student_first_name,
                        "LastName": student_last_name,
                        "CourseName": course_name}
            student_data.append(student)
            print(f"You have registered {student_first_name} {student_last_name} for {course_name}.")
        except ValueError as e:
            IO.output_error_message(message = "Values of data type is incorrect", error=e)
        except Exception as e:
            IO.output_error_message(message = "Error: There was a problem with your entered data.", error=e)
        return student_data

students = FileProcessor.read_data_from_file(FILE_NAME=FILE_NAME, student_data=students)
# Present and Process the data
while (True):

    IO.output_menu(MENU)

    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":  # This will not work if it is an integer!
        IO.input_student_data(student_data=students)
        continue

    # Present the current data
    elif menu_choice == "2":
        IO.output_student_name_and_courses(student_data=students)
        continue

    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME=FILE_NAME, student_data=students)
        continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, or 3")

print("Program Ended")
