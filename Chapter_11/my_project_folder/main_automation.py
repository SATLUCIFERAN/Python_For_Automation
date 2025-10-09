
import my_helpers
import datetime

messy_string = "  HELLO world  "
cleaned = my_helpers.clean_text(messy_string)
print(cleaned) # Output: Hello world

today = datetime.date.today()
formatted_today = my_helpers.format_date(today)
print(formatted_today) # Output: September 14, 2025