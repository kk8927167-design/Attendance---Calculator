total_classes = int(input("Enter total classes: "))
attended_classes = int(input("Enter attended classes: "))

attendance = (attended_classes / total_classes) * 100

print(f"Attendance Percentage: {attendance:.2f}%")
