print("part-1")
file = open("animal.txt", "w")
file.write("1. Tiger: The tiger (Panthera tigris) is a large cat and a member of the genus Panthera native to Asia.\n")
file.write("2. Leopard: The leopard (Panthera pardus) is one of the five extant cat species in the genus Panthera. \n")
print("Successfully wrote to animal.txt!\n")

print("part-2")
file = open("animal.txt", "r")
print("===About 2 animals from animal.txt===")
content = file.read()
print(content)
 
print("part-3")
file = open("animal.txt", "a")
dog = "3. The dog (Canis familiaris or Canis lupus familiaris) is a domesticated descendant of wolves. Also called the domestic dog.\n"
cat = "4. The cat (Felis catus), also called domestic cat and house cat, is a small domesticated carnivorous mammal.\n "
file.write(dog)
file.write(cat)
print("Successfully appended other animals to animal.txt!\n")

print("part-4")
file = open("animal.txt", "r")
content = file.read()
print("===Upgraded list from animal.txt===")
print(content)