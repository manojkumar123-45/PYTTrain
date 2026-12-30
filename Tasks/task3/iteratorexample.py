seats = ["A1", "A2", "A3", "A4"]

seat_iterator = iter(seats)

print(next(seat_iterator))
print(next(seat_iterator))
print(next(seat_iterator))

#hospitalpatient using enumerate function to assign unique patient numbers starting from 101
patients = ["Arun", "Rahul", "Kiran", "Suresh"]

for patient_op, patient in enumerate(patients, start=101):
    print(patient_op, patient)

#zipping two lists together to create a list of tuples containing the location and tracking ID for each delivery
locations = ["Chennai", "Bangalore", "Hyderabad"]

tracking_ids = [101, 102, 103]

deliveries = zip(locations, tracking_ids)

for location, tracking_id in deliveries:
    print(tracking_id, location)