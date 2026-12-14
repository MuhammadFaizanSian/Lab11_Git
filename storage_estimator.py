# Storage estimator project 
# Taking input data
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Performing Calculations
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Printing Statements
print("\n----- Storage Estimation Report -----")
print(f"Student: {student_name}")
print(f"Total storage (MB): {total_mb:.2f}")
print(f"GB Conversion: {total_mb:.2f} MB / 1024 = {total_gb:.2f} GB")
print(f"Ideal transfer time (seconds): {transfer_seconds:.2f}")
print(f"Ideal transfer time (minutes): {transfer_minutes:.2f}")
print("Calculation completed successfully!")