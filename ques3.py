grade_point = {
    'O' : 10,
    'A+' : 9,
    'A' : 8,
    'B+' : 7,
    'B' : 6,
    'C' : 5, 
    'D' : 4,
    'E' : 3
}

grades = {
    101 : ['A', 'B+', 'O', 'A+'],
    102 : ['B', 'O', 'A+', 'D'],
    103 : ['A+', 'O', 'E', 'O']
}

calc_cgpa = lambda grade_list: round(sum(grade_point[g] for g in grade_list) / len(grade_list), 2)

cgpa = {roll: calc_cgpa(glist) for roll, glist in grades.items()}

print(grades)
print(cgpa)
