has_id = input("Do you have a ID? (yes/no): ").lower()
has_social = input("Do you have a social security card? (yes/no): ").lower()
if has_id == "yes" or has_social == "yes":
    print("You may open a credit card.")
else:
    print("You need to provide a Valid ID or have a valid Social")
