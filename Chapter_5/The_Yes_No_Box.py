
is_sunny = True
is_power_saving_mode = False

# We use a variable to store the result of our check.
# The 'and' keyword means BOTH conditions must be True.
can_perform_task = is_sunny and not is_power_saving_mode

# The 'if' statement is our first look at a guard in action.
# It checks if the value of `can_perform_task` is True.
if can_perform_task:
    print("Conditions are perfect! Let's get this task done.")
else:
    print("Not a good time. Conditions are not met.")