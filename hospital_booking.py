appointments = [
    ["Dr. Ahmed", "2026-12-27", "10:00"],
    ["Dr. Sara", "2026-12-27", "11:00"]
]

patient_name = input("Enter patient name: ")
doctor_name = input("Enter doctor name: ")
appointment_date = input("Enter appointment date (YYYY-MM-DD): ")
appointment_time = input("Enter appointment time (HH:MM): ")

duplicate = False

for appointment in appointments:
    if (appointment[0] == doctor_name and
        appointment[1] == appointment_date and
        appointment[2] == appointment_time):
        duplicate = True
# Validate patient name before confirming the booking
if patient_name.strip() == "":
    print("Booking rejected: Patient name cannot be empty.")

elif duplicate:
    print("Booking rejected: This appointment is already booked.")

else:
    appointments.append([doctor_name, appointment_date, appointment_time])
    print("Booking successful!")
    print("Patient:", patient_name)
    print("Doctor:", doctor_name)
    print("Date:", appointment_date)
    print("Time:", appointment_time)
