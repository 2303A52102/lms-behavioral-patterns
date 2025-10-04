# lms_commands.py

from command_pattern import Command

# Receiver
class LMS:
    def enroll_course(self, student_name, course_name):
        print(f"{student_name} enrolled in {course_name}")

    def drop_course(self, student_name, course_name):
        print(f"{student_name} dropped {course_name}")

    def submit_assignment(self, student_name, assignment_name):
        print(f"{student_name} submitted assignment: {assignment_name}")

# Concrete Commands
class EnrollCommand(Command):
    def __init__(self, lms: LMS, student_name, course_name):
        self.lms = lms
        self.student_name = student_name
        self.course_name = course_name

    def execute(self):
        self.lms.enroll_course(self.student_name, self.course_name)

class DropCommand(Command):
    def __init__(self, lms: LMS, student_name, course_name):
        self.lms = lms
        self.student_name = student_name
        self.course_name = course_name

    def execute(self):
        self.lms.drop_course(self.student_name, self.course_name)

class SubmitCommand(Command):
    def __init__(self, lms: LMS, student_name, assignment_name):
        self.lms = lms
        self.student_name = student_name
        self.assignment_name = assignment_name

    def execute(self):
        self.lms.submit_assignment(self.student_name, self.assignment_name)

# Invoker
class ActionInvoker:
    def __init__(self):
        self.commands = []

    def store_and_execute(self, command: Command):
        self.commands.append(command)
        command.execute()
