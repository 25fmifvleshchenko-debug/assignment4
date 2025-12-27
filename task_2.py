def get_grade(score1):
    if score1>=90:
        return"A"
    elif score1>=80:
        return"B"
    elif score1>=70:
        return"C"
    elif score1>=60:
        return"D"
    else:
        return"F"
scores = [95, 45, 78, 82, 60]
for score in scores:
    print(get_grade(score))