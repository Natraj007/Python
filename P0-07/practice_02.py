user_email = input("Enter the user email: ")

rm_space_user_email = user_email.strip()
print(f"after removing extra spaces: '{rm_space_user_email}'")

lower_user_email = rm_space_user_email.lower()
print(f"after making it lower case: '{lower_user_email}'")

pos_user_email = lower_user_email.find("@")
print(f"Position of '@' in the email: '{pos_user_email}'")

extract_user_name = lower_user_email[:pos_user_email]

extract_user_domain = lower_user_email[pos_user_email + 1:]

print(f"The original email is: {lower_user_email}\nThe user name is: {extract_user_name}\nThe user domain is: {extract_user_domain}")