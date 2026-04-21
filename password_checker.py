print("=== Password Checker  ===")

password = input("Write your password for checking: ")
length = len(password)
has_upper = False
has_lower = False
has_number = False
has_special = False
 
for char in password:
 if char.isupper(): 
    has_upper = True
 elif char.islower(): 
    has_lower = True
 elif char.isdigit(): 
    has_number = True
 elif not char.isalnum(): 
    has_special = True
print(f"\n--- Report ---")
print(f"Length: {length}")
print(f"Uppercase: {has_upper}")
print(f"Lowercase: {has_lower}")
print(f"Number: {has_number}")
print(f"Special: {has_special}")
print(f"--------------")

score = 0
if length >= 8:
 score += 1
if has_upper:
 score += 1
if has_lower:
 score += 1
if has_number:
 score += 1
if has_special:
 score += 1
if score == 5:
    print("Status: very very  STRONG")
    print("Reason: All things are present, no one can break it")
elif score == 4:
    print("Status: STRONG")
    print("Reason: one thing is not present, add that also for more security")
elif score == 3:
 print("Status: NORMAL")
 print("Reason: two things are absent making it easir for an hacker to break it down")
else:
 print("Status: WEAK")
 print("Reason: i think no one give such a password to protect privacy")



   # Secret Locker
print("\n--- Secret Locker ---")

    # File Name
file_name = "secret.txt"

  # open the file and write the password
secret_file = open(file_name, "w")    # w used for writing
encrypt_password = password[::-1]
secret_file.write("New Password: " + encrypt_password)
secret_file.close()

print("Done, Password is saved in \'secret.txt' file")
print("Check the folder a file will be created")



     # Decryption Part
print("\n--- Decryption ---")

  # Reading the file
read_file = open("secret.txt", "r")   # r used for reading
file_data = read_file.read()
read_file.close()

print("The file contains this data:", file_data)

encrypt_password_from_file = file_data.split(": ")[1]  # To isolste the password from saved file

correct_password = encrypt_password_from_file[::-1]     # To make the password in correct arrangment

print("Decrypted Original Password:", correct_password)
