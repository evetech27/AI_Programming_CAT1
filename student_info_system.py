def save_to_file(student_list):
    with open("students.txt", "w")as file: 
        for student in student_list:
            line = f"ID: {student['student_id']} | Name: {student['name']} | Tool: {student['favorite_AI_tool']}\n"
            file.write(line)
            print("\n[success] Data saved to students.txt")
# Initializing an empty list to store student dictionaries
all_students = []

print("--- AI Student Info System ---")

#1. Ask for student details
name = input("Enter Student Name: ")
student_id = input("Enter student ID: ")
favorite_tool = input("Enter favorite AI Tool: ")

#2. Save data in a python dictionary
student_data = {
    "name": name,
    "student_id": student_id,
    "favorite_AI_tool": favorite_tool
}
#3. Append dictionary to the list
all_students.append(student_data)

#4. Print results neatly formatted 
print(f"\nTotal Students:{len(all_students)}")
for s in all_students:
    print(f"Name: {s['name']},ID: {s['student_id']}, Tool:{s['favorite_AI_tool']}")
 
 #5. call the function
save_to_file(all_students)
 