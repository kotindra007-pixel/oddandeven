student={"name":"praveen","age":20,"courses":"ECE"}
print("Name:", student["name"])
print("Age:", student["age"])
print("Courses:", student["courses"])
print("Grade (safe get):",student.get("grade","Not assigned"))
student["grade"]="A"
print("Updated dict:",student)
nums=[10,20,10, 30, 20, 70, 50]
unique_nums=set(nums)
print("Unique set:",unique_nums)
print("Is 30 in set?",30 in unique_nums)
print("hash of 'apple':",hash("apple"))
print("hash of 'student':",hash(student["name"][0]))