import matplotlib.pyplot as plt 

student_names = ["Sanjay", "Micheal", "Nicole", "Sam", "Kotha", "Rafy", "Luna", "Freya"]
student_marks = [25, 45, 40, 35, 45, 35, 20, 40]

marks_perc = []
for x in student_marks:
    res = (x/50)*100
    marks_perc.append(res)

print(marks_perc)

def line_chart_of_students_and_marks():
    plt.plot(student_names, student_marks)
    plt.title("Students Mark graph")
    plt.xlabel("student names")
    plt.ylabel("student marks")
    plt.show()

line_chart_of_students_and_marks()

def percentage_bar_Chart():
    plt.plot(student_names, marks_perc)
    plt.title("Students percentage graph")
    plt.xlabel("student names")
    plt.ylabel("marks percentage")
    plt.show()

    percentage_bar_Chart