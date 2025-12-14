class Student:
    def __init__(self,Name,Rollno,Marks):
        self.name=Name
        self.Rollno=Rollno
        self.marks=Marks

    def total(self):
        return sum(self.marks.values())    
    
    def average(self):
        return self.total()/len(self.marks)
    
    def grade(self):
        avg=self.average()
        if avg>=90:
            return "A"
        elif avg>=75 :
            return "B"
        elif avg>=65:
            return "C"
        else:
            return"D"
        

    def to_dict(self):
        data={
            "Name":self.name,
            "Roll NO":self.Rollno,
            "Total":self.total(),
            "Average":self.average(),
            "Grade":self.grade()
        


        }   

        return {**data,**self.marks}
 
 