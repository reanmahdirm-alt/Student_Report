Name       = str(input("What is your name? :"))
Name1 = len(Name)
ID         = int(input('What is your student ID? :'))
Department = str(input('What is your Department? :'))


Subjects = ["Python", "Math", "English", "Physics", "ICT"]
Marks = {}

for x in Subjects :
    mark = float(input(f'Enter your Marks on {x} :'))
    Marks[x] = mark



totalmarks = sum(Marks.values())
length = len(Marks.values())



Average = totalmarks / length



Highestmark = max(Marks.values())


Lowestmark = min(Marks.values())



print("We need a verification password to make sure you are a student")
Pass = input("What is your password? :")
while True :
    if Pass == "python123":
        print("Verification successfull")
        print("------------------------------")
        print("Student Report".upper())
        print("------------------------------")
        print(f'Name : {Name.upper()} , ({Name.lower()}) , ({Name1}) , ({Name[:3]}), ({Name[-3:]})')
        print(f'ID : {ID}')
        print(f'Department : {Department}')

        print("------------------------------")



        for key, value in Marks.items():
            if 80 <= value <= 100:
                print(f'{key} : {value}  (A+)')
            elif 70 <= value <= 79:
                print(f'{key} : {value}  (A)')     
            elif 60 <= value <= 69:
                print(f'{key} : {value}  (A-)')
            elif 50 <= value <= 59:
                print(f'{key} : {value}  (B)')
            elif 40 <= value <= 49:
                print(f'{key} : {value}  (C)')       
            else:
                print(f'{key} : {value}  (F)')

        print("--------------------------------------")

        print(f'Total Marks : {totalmarks}')
        print(f'Average Marks : {Average}')
        print(f'Highest : {Highestmark}')
        print(f'Lowest : {Lowestmark}')
    

        if 40 > Lowestmark :
            print("Grade : F ")
            print("Status : Failed")
        else :
            if 80<= Average <= 100 :
                print("Grade : A+")
            elif 70 <= Average <= 79 :
                print("Grade : A")
            elif 60 <= Average <= 79 :
                print("Grade : A-")
            elif 50 <= Average <= 59:
                print("Grade : B")
            elif 40 <= Average <= 49 :
                print("Grade : C")
            else:
                print("Grade : F")
            print("Status : Passed")
    


        print("======================================")
        break
    else :
        print("Wrong Password ! Try Again! ")  
        Pass = input("What is your password? :")



print("====================================")
print ("Unlocked New Arena!","Set Example!")
print("====================================")
sports = {"Football", "Cricket", "Badminton"}
clubs = {"Programming", "Cricket", "Photography"}

print("Common items:", sports.intersection(clubs))
print("All unique items:", sports.union(clubs))



print("====================================")
print ("Unlocked New Arena!","Set Example!")
print("====================================")
print("Let me teach you about Days of a Week!")
print("------------------------------------")
weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

print("First day:", weekdays[0])
print("Last day:", weekdays[-1])
print("Total number of days:", len(weekdays))