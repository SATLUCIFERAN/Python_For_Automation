
import re

messy_text = ("Call me at 555-123-4567 or email me at example@email.com. "
              "Or try (123) 456-7890. My friend's number is 987.654.3210, "
              "and my cell is 555-555-5555.")

phone_pattern = r'\d{3}[-.\s]?\d{3}[-.\s]?\d{4}'


found_numbers = re.findall(phone_pattern, messy_text)


print("Found these numbers:")
for number in found_numbers:
    print(number)