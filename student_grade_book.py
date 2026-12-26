student_score_1 = {"name":"Alice" ,"score" : 78}
student_score_2 = {"name":"Jacob" ,"score" : 89}
student_score_3 = {"name":"Jack" ,"score" : 95}
student_score_4 = {"name":"Samantha" ,"score" : 69}
student_score_5 = {"name":"Laila" ,"score" : 72}

average = (78 + 89 + 95 + 69 + 72)/5
print("The average score is " ,average)

names = {"Alice","Jacob","Jack","Samantha","Laila"}

chosen_name = str(input("Enter the name you want to see the score from"))

if chosen_name not in names:
    print("Sorry ,we don't currently have this person's score")

if chosen_name == ("Alice"):
    print("Her score is 78")