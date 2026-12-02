student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
# 1 byte = 8 bits, so MB is converted to megabits to match the Mbps speed
total_megabits = total_mb * 8
# time = amount of data / speed
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", round(total_gb, 2))
print("Ideal transfer time (seconds):", round(transfer_seconds, 2))
print("Ideal transfer time (minutes):", round(transfer_minutes, 2))