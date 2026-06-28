from collections import Counter

ratings=[2,5,1,3,3,2,3,3,2,4,3,4,4,4,4,3,4,4,3,4,1,3,3,1,2,3,1,3,3,3,4,3,4,3,1,2,3,4,3,2,4,2,4,3,]

total=0
for rating in ratings:
     total = total + rating
average = total / len(ratings)
print("avergae confidence level in HTML && CSS is", average)
    

def average(ratings):
    total=0
    for rating in ratings:
        total = total + rating
    average = total / len(ratings)
    return average

html_ratings = [1,4,1,3,3,1,3,1,2,4,3,2,3,4,2,3,2,3,1,1,1,1,1,1,2,1,1,2,2,1,3,1,3,3,1,2,1,2,3,1,2,1,3,1,1,]

print("Average HTML rating:", average(html_ratings))

def average(ratings):
    total=0
    for rating in ratings:
        total = total + rating
    average = total / len(ratings)
    return average

faculties = [
    "BIT","BIT","BIT","Engineering","Engineering","CSIT","CSIT","CSIT",
    "BIT","BIT","BIT","BIT","BCA","BCA","BCA","BCA","CSIT","CSIT","CSIT",
    "Engineering","Engineering","CSIT","Engineering","Engineering",
    "Engineering","Engineering","BCA","BIT","Engineering","Engineering",
    "Engineering","BIT","Engineering","Engineering","BCA","Engineering",
    "Engineering","BIT","Highschoolgraduate","Engineering","BIM","BIM",
    "Engineering","HighSchool","Engineering"
]
counts = Counter(faculties)
print(counts)


semesters = ["4th","6th","4th sem","4th","6th","4th","Fourth","4th","4th","6th semester","6th","IV","4th","4th","4th","4th","4th","4th","Second","6th","Sixth","2nd","6th","6th Semester","6th semester","6th","4th Semester","4th","6th","4th Semester","Graduated","4th","6TH","6th","Fourth","6th semester","6th semester","4th","Not enrolled","6th semester","6th","Sixth","6th sem","11th","6th"]

print(Counter(semesters))



#HTMk Average : 3.0
#js Average :1.95




