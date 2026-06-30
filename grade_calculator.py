# Student Grade Calculator

print("===== Student Grade Calculator =====")

# Input marks
subject1 = int(input("Enter marks for Subject 1: "))
subject2 = int(input("Enter marks for Subject 2: "))
subject3 = int(input("Enter marks for Subject 3: "))
subject4 = int(input("Enter marks for Subject 4: "))
subject5 = int(input("Enter marks for Subject 5: "))

# Calculate total, average, and percentage
total = subject1 + subject2 + subject3 + subject4 + subject5
average = total / 5
percentage = average

# Determine grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Determine pass/fail
if percentage >= 40:
    result = "PASS"
else:
    result = "FAIL"

# Display results
print("\n========== RESULT ==========")
print(f"Total Marks   : {total}/500")
print(f"Average Marks : {average:.2f}")
print(f"Percentage    : {percentage:.2f}%")
print(f"Grade         : {grade}")
print(f"Result        : {result}")
print("============================")