def calculate_average(m):
    return sum(m)/len(m)
def find_top_performer(stu):
    avg= {name: round(calculate_average(m), 2) for name,m in stu.items()}
    top_student = max(avg, key=avg.get)
    return avg, top_student
# -------- Main Execution --------
if __name__ == "__main__":
    stu={}
    n=int(input("Enter number of students:"))
    for i in range(n):
        name=input(f"Enter name of student-{i+1}: ")
        m= list(map(int, input(f"Enter marks of {name} separated by space: ").split()))
        stu[name] = m
    avg, top_student=find_top_performer(stu)
    print("Average Marks:",avg)
    print("Top Performer:", top_student)
