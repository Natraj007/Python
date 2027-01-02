full_name = input("Enter your full name: ")
print(f"user enetered full name is '{full_name}'")

result_full_name = full_name.strip()
print(f"after stripping away unecessary empty spaces: '{result_full_name}'")

lowercase = result_full_name.lower()
print(f"user entered name in lowercase: '{lowercase}'")

indi_words = lowercase.split()
print(f"split into individual words: '{indi_words}'")

join_words = "-".join(indi_words)
print(f"joined the words with a seperator '-': '{join_words}'")

print(f"The Actual User entered Name: {full_name}\nFull Name: {join_words}")