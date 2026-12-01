# student_scores = {
#     'Harry': 88,
#     'Ron': 78,
#     'Hermione': 95,
#     'Draco': 75,
#     'Neville': 60
# }
# student_grades = {}
# for name in student_scores:
#     if student_scores[name]>90:
#         student_grades[name] = "Outstanding"
#     elif student_scores[name]>80:
#         student_grades[name] = "Exceeds Expectations"
#     elif student_scores[name]>70:
#         student_grades[name] = "Acceptable"
#     else:
#         student_grades[name] = "Fail"
# print(student_grades["Hermione"])
# print(student_grades["Neville"])
capitals = {
    "France": "Paris",
    "Germany": "Berlin",
}
# travel_log = {
#     "France" : ["Paris", "Lille","Dijon"],
#     "Germany" : ["Berlin","Stuttgart"],
# }
#print(travel_log["France"][1])
nested_list = ["A","B",["C","D"]]
print(nested_list)
print(nested_list[0])
print(nested_list[1])
print(nested_list[2][1])
travel_log = {
  "France": {
    "cities_visited": ["Paris", "Lille", "Dijon"],
    "total_visits": 12
   },
  "Germany": {
    "cities_visited": ["Berlin", "Hamburg", "Stuttgart"],
    "total_visits": 5
   },
}
print(travel_log)
print(travel_log["France"]["cities_visited"][1])
print(travel_log["Germany"]["cities_visited"][2])
print(travel_log["Papaya"])
