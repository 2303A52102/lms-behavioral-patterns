# main.py

from observer_pattern import Student, Course
from strategy_pattern import GradingSystem, PercentageGrading, CGPAGrading, PassFailGrading
from lms_commands import LMS, EnrollCommand, DropCommand, SubmitCommand, ActionInvoker

# ===== Observer Pattern =====
course_python = Course("Python Programming")

student_anna = Student("Anna")
student_bob = Student("Bob")

course_python.subscribe(student_anna)
course_python.subscribe(student_bob)

course_python.publish_update("New assignment released!")
course_python.publish_update("Midterm grades published.")

# ===== Strategy Pattern =====
grading = GradingSystem(PercentageGrading())
print("\nAnna's grade:", grading.grade(85))

grading.set_strategy(CGPAGrading())
print("Anna's grade (CGPA):", grading.grade(85))

grading.set_strategy(PassFailGrading())
print("Anna's grade (Pass/Fail):", grading.grade(85))

# ===== Command Pattern =====
lms_system = LMS()
invoker = ActionInvoker()

enroll_command = EnrollCommand(lms_system, "Anna", "Python Programming")
submit_command = SubmitCommand(lms_system, "Anna", "Assignment 1")
drop_command = DropCommand(lms_system, "Bob", "Python Programming")

invoker.store_and_execute(enroll_command)
invoker.store_and_execute(submit_command)
invoker.store_and_execute(drop_command)
