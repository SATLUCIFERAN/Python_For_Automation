
import datetime
from icalendar import Calendar, Event

# 1. Create the main calendar object
# This is like creating the blank blueprint for our calendar.
cal = Calendar()

# 2. Add some required calendar properties
# The "prodid" is a unique identifier. It's like the name of our blueprint.
# The "version" is also required for a valid .ics file.
cal.add('prodid', '-//My Calendar Genius//example.com//')
cal.add('version', '2.0')

# 3. Create the first event (a meeting)
# We use the 'Event()' class to create a new calendar entry.
event1 = Event()
event1.add('summary', 'Project Status Meeting')
event1.add('dtstart', datetime.datetime(2025, 9, 25, 10, 0, 0, tzinfo=datetime.timezone.utc))
event1.add('dtend', datetime.datetime(2025, 9, 25, 11, 0, 0, tzinfo=datetime.timezone.utc))
event1.add('dtstamp', datetime.datetime(2025, 9, 23, 15, 0, 0, tzinfo=datetime.timezone.utc))

# Add a description and location.
event1.add('description', 'Discuss Q3 progress and next steps for the new feature.')
event1.add('location', 'Conference Room A')

# 4. Create the second event (an all-day event)
event2 = Event()

# Note that for all-day events, the start and end dates do not have a time.
event2.add('summary', 'Company Holiday Party')
event2.add('dtstart', datetime.date(2025, 12, 24))
event2.add('dtend', datetime.date(2025, 12, 25)) # The end date is exclusive.
event2.add('dtstamp', datetime.datetime(2025, 9, 23, 15, 0, 0, tzinfo=datetime.timezone.utc))

# 5. Add our events to the main calendar
cal.add_component(event1)
cal.add_component(event2)

# 6. Write the calendar data to a file
# We open a new file named "MyCalendar.ics" and write the calendar data to it.
with open('MyCalendar.ics', 'wb') as f:
    f.write(cal.to_ical())

print("A new calendar file has been created!")
print("You can find 'MyCalendar.ics' in your folder.")