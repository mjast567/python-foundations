programming_dictionary = {
    "Bug": "An error in a program that prevents the program from running as expected.",
    "Function": "A piece of code that you can easily call over and over again.",
    "Loop":"The action of doing something over and over again",
    123:"Cos przypisane do cyfry",
}
template_dictionary = {"Key":"Value"}
print(programming_dictionary["Bug"])
print(programming_dictionary["Function"])
print(programming_dictionary["Loop"])
print(programming_dictionary[123])
programming_dictionary[123]=("Zmieniona wartosc")
print(programming_dictionary[123])
print(programming_dictionary)
#Wipe existing dictionary
# programming_dictionary={}
# print(programming_dictionary)
#Editing existing dictionary
programming_dictionary[123]="A moth in your computer"

#Loop through a dictionary
for key in programming_dictionary:
    print(programming_dictionary[key])