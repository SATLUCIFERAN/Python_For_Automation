
name = "Alex"
current_weather = "75°F and sunny"
tasks_today = 3
is_coffee_brewed = True

# The OLD, messy way of doing things (don't do this!)
old_message = "Good morning, " + name + "! The weather is " + current_weather + ". You have " + str(tasks_today) + " tasks today. Coffee brewed: " + str(is_coffee_brewed) + "."

# The NEW, elegant f-string way (the right way!)
# Notice how easy it is to read and what's happening.
fstring_message = f"Good morning, {name}! The weather is {current_weather}. You have {tasks_today} tasks today. Coffee brewed: {is_coffee_brewed}."

print("This is the OLD way:")
print(old_message)
print("\nThis is the NEW way:")
print(fstring_message)