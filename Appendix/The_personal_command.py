
class NotificationBot:
    MAX_TASKS = 100 # Class Attribute
    
    def __init__(self, channel):
        self.channel = channel
        self.task_count = 0 

    # 1. INSTANCE METHOD: Must accept 'self'
    def send_alert(self):
        if self.task_count < self.MAX_TASKS:
            print(f"[{self.channel}] Alert dispatched.")
            self.task_count += 1
        else:
            print(f"[{self.channel}] Error: Max tasks reached.")

# Execution
slack_clone = NotificationBot(channel="#finance-reports")
slack_clone.send_alert()