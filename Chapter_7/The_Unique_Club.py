
#### Create (with duplicates, which will be removed): ####
# Sets are unordered, so the output might look different each time.
email_list = {"me@gmail.com", "you@gmail.com", "me@gmail.com", 
              "another@example.com", "you@gmail.com"}
print(f"Unique emails: {email_list}")
# Example Output: Unique emails: {'another@example.com', 'me@gmail.com', 'you@gmail.com'}


#### Add: Use .add() to add a new item. ####
email_list.add("new_friend@example.com")
print(f"After adding a new email: {email_list}")
# Example Output: After adding a new email: {'another@example.com', 'new_friend@example.com', 'me@gmail.com', 'you@gmail.com'}



#### Check Membership: The in keyword is super fast with sets. ####
is_my_email_present = "me@gmail.com" in email_list
print(f"Is 'me@gmail.com' in the list? {is_my_email_present}")
# Output: Is 'me@gmail.com' in the list? True

is_fake_email_present = "fake@example.com" in email_list
print(f"Is 'fake@example.com' in the list? {is_fake_email_present}")
# Output: Is 'fake@example.com' in the list? False


#### Slicing ####
# A longer tuple representing a time series:
# (year, month, day, hour, minute, second)
date_parts = (2025, 9, 14, 10, 30, 0)
print(f"date_parts:{date_parts}")

# Get the date part using a slice
date_only = date_parts[:3]
print(f"date_only: {date_only}")
# Output: (2025, 9, 14)

# Get the last two items using a negative index
time_end = date_parts[-2:]
print(f"time_end: {time_end}")
# Output: (30, 0)

# Get every other item from the tuple
every_other = date_parts[::2]
print(f"every_other:{every_other}")
# Output: (2025, 14, 30)


#### Slicing: ####
# First, convert the set to a list.
email_list_as_list = list(email_list)
print(f"email_list_as_list:{email_list_as_list}")

# Now you can slice the list
first_two_emails = email_list_as_list[:2]
print(f"first_two_emaild:{first_two_emails}")
# Output (unordered): ['me@gmail.com', 'you@gmail.com']