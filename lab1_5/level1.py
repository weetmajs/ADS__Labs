def remove_male_course6_dorm(arr):
    return [s for s in arr if not (s.course == 6 and s.gender == "M" and s.dorm)]
