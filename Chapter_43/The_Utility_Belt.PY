
class NotificationBot:    
    @staticmethod
    def format_timestamp(raw_time_str):        
        if len(raw_time_str) != 4 or not raw_time_str.isdigit():
            return "Invalid Time"
            
        hour = int(raw_time_str[:2])
        minute = raw_time_str[2:]
        ampm = "AM" if hour < 12 else "PM"
        hour = hour % 12
        hour = 12 if hour == 0 else hour
        return f"{hour}:{minute} {ampm}"
    
formatted_time = NotificationBot.format_timestamp("1430")
print(f"Formatted Time: {formatted_time}")





