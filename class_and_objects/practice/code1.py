# Create a Student class with:
# - Instance attributes: name, marks.
# - Class attribute: college.
# - Instance method: display_details().
# - Instance method: is_passed() that returns True if marks are at least 40.


class Student:

    college_name="SIET"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_details(self):
        print(self.name)
        for sub in self.marks:
            print(sub)
        print(self.college_name)

    def is_passed(self):

        return all(sub >= 40 for sub in self.marks)

        # for sub in self.marks:
        #     if sub<40:
        #         return False
        # else:
        #     return True 

s1=Student("Namit",[30,40,50])
s2=Student("Mayank",[20,10,50])
s3=Student("Sonika",[80,50,60])

s2.display_details()
print(s2.is_passed())
print(s3.is_passed())