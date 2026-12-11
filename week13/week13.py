# ages ={"Ayşe": 20, "Can": 19,"Zeynep": 21}
from encodings import normalize_encoding

# empyt = {}
# print(ages)
# print(len(ages))
#
# print(ages["Ayşe"])
# for key in ages.keys():
#     print(key)
#
# for value in ages.values():
#     print(value)
#
# for key , value in ages.items():
#     print(key , value)
#
# print(ages["Can"])
#
# ages["Mehmet"]= 30
# ages["Veli"] = 40
# print(ages["Veli"])
# ages[0]="Onur"
# ages[1]=[1,2,3,4,5]
# print(ages)

# fruits = ["elma","armut","elma","muz","elma","muz","muz"]
#
# counts = {}
#
# for fruit in fruits:
#     if fruit in fruits:
#         counts[fruit]+=1
#     else:
#         counts[fruit]=1
#
# print(counts)

# def letterTable(text):
#     alphabet="abcdefghıijklmnopqrstuvwxyz"
#     count={}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] +=1
#             else:
#                 count[ch] =1
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence= input("Enter a sentence: ")
# letterTable(sentence)

# def letterTable(text):
#     text = text.lower()
#     for letter in "abcdefghijklmnopqrstuvwxyz":
#         n = text.count(letter)
#         if n > 0:
#             print(letter,n)

# def add_fruit(inventory , fruit , guantity = 0):
#     if fruit in inventory:
#         inventory[fruit] += guantity
#     else:
#          inventory[fruit] = guantity
#
# new_inventory ={}
# add_fruit(new_inventory , "strawberry",10)
# print("strawberry" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory , "strawberry",25)
# print(new_inventory)
#
# add_fruit(new_inventory , "bananas")
# print(new_inventory)
# for key , value in new_inventory.items():
#     print(key,value)

# def trasnlator(sentence):
#     pirate = {"sir":"matey","hotel": "fleabag inn" ,"student":"swabbie","boy":"matey",
#               "madam":"proud beauty","professor": "foul blaggart","hello":"avast","students":"swabbies"}
#     result=[]
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
# print(trasnlator("hello there students"))

# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#  "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
# def average(scores):
#     total=0
#     for score in scores:
#         total+=score
#     return total / len(scores)
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def reportGrades(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name , round(avg,1),getGrade(avg))
#
# def topStudents(scores):
#     best= None
#     for name in scores:
#         if best is None or average(scores[name]) > average(scores[best]):
#             best = name
#     return best
#
# reportGrades(grades)
# print("en yüksek ortalama", topStudents(grades))
