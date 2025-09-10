def calculate_positive_feedback(rat):
    if not rat: 
        return 0.0
    pc=sum(1 for r in rat if r >= 4)
    p=(pc/len(rat))*100
    return round(p,2)
# -------- Main Execution --------
if __name__ == "__main__":
    rat= eval(input("Ratings: "))
    res= calculate_positive_feedback(rat)
    print(f"Positive Feedback: {res}%")
