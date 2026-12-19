class student():
    def __init__(self,name,roll,grade):

     self.name=name
     self.roll=roll 
     self.grade=grade
    def display(self):
       print(f'hi {self.name}  your roll is {self.roll} and you     are in {self.grade}')
s1=student('john',34,'grade2')
s1.display()

