import secrets
import string

# 1. Define our character set.
# The 'string' module is our toolbox for common character sets.
# It saves us from typing out all the letters, numbers, and symbols ourselves.
all_characters = string.ascii_letters + string.digits + string.punctuation

# 2. Define the desired password length.
password_length = 16

# 3. Use the 'secrets' module to generate the password.
# This line is the real magic. We're asking the `secrets` toolbox to
# "choose" a character from `all_characters` for us, and it will do this
# `password_length` number of times, all in one quick, elegant operation.
secure_password = ''.join(secrets.choice(all_characters) for i in range(password_length))

print(f"Your super secure, randomly generated password is: {secure_password}")
print("Go ahead, try to remember that one! Or better yet, use a password manager!")