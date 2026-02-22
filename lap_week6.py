##Q1##   

numbers = []

for i in range(5):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)


total = sum(numbers)
average = total / len(numbers)
maximum = max(numbers)
minimum = min(numbers)


print("Numbers:", numbers)
print("Sum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)
###########################################
## Q2 ##

words = []

for i in range(5):
    word = input(f"Enter word {i+1}: ")
    words.append(word)


words_tuple = tuple(words)


print("Tuple:", words_tuple)
print("First word:", words_tuple[0])
print("Last word:", words_tuple[-1])
print("Total number of words:", len(words_tuple))


search_word = input("Enter a word to search: ")

if search_word in words_tuple:
    print("The word exists in the tuple.")
else:
    print("The word does not exist in the tuple.")
#######################################
## Q3 ##

students = {}

for i in range(3):
    name = input(f"Enter student {i+1} name: ")
    score = float(input(f"Enter {name}'s score: "))
    students[name] = score

print("Students and their scores:")
for name, score in students.items():
    print(name, ":", score)

highest_student = max(students, key=students.get)

print("Student with highest score:", highest_student)
print("Highest score:", students[highest_student])
##################################################
##Q4##
list1 = list(map(int, input("Enter numbers for list 1 separated by spaces: ").split()))
list2 = list(map(int, input("Enter numbers for list 2 separated by spaces: ").split()))

set1 = set(list1)
set2 = set(list2)

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)
difference_set = set1.difference(set2)

print("Set 1:", set1)
print("Set 2:", set2)
print("Union:", union_set)
print("Intersection:", intersection_set)
print("Difference (Set1 - Set2):", difference_set)
#############################################
##Q5##
names = []

for i in range(5):
    name = input(f"Enter name {i+1}: ")
    names.append(name)

names_tuple = tuple(names)
print("Tuple of names:", names_tuple)

name_lengths = {name: len(name) for name in names}
print("Dictionary (Name: Length):", name_lengths)

unique_lengths = set(name_lengths.values())
print("Unique name lengths:", unique_lengths)
####################### 