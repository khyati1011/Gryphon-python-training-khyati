class student:
    __marks=0
    def __init__(self):
        self.__marks = 0

    def set_marks(self, marks):
        self.__marks = marks
        print("Update marks")

    def add_marks(self, marks):
        self.__marks += marks
        print("Add marks")

    def get_marks(self):
        print(self.__marks)        

s = student()
s.set_marks(80)
s.add_marks(20)
s.get_marks()
        