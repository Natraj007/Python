messy_csv_line = input("Enter csv file content: ")
print(f"The line is '{messy_csv_line}'")

sp_csv_line = messy_csv_line.split(",")
print(f"The seperated words are: '{sp_csv_line}'")

clean_name = sp_csv_line[0].strip()
clean_email = sp_csv_line[1].strip()
clean_city = sp_csv_line[2].strip()

print(f"The first Line: {clean_name}")
print(f"The second Line: {clean_email}")
print(f"The thrid Line: {clean_city}")

lower_email = clean_email.lower()
print(f"The email is: {lower_email}")

pos_email = lower_email.find("@")

extract_username = lower_email[:pos_email]
extract_domain = lower_email[pos_email + 1:]

print(f"The username is: {extract_username}\nThe domain is: {extract_domain}")


print("\n----------- CLEANED CSV RECORD ------------")
print(f"Name: {clean_name}")
print(f"Email: {lower_email}")
print(f"City: {clean_city}")
print(f"Email Domain: {extract_domain}")
print("--------------------------------------------")