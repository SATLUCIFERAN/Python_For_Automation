
import json

class NotificationBot:    
    def __init__(self, channel):        
        self.channel = channel     
    
    @classmethod
    def create_from_config(cls, config_path):        
        print(f"Factory receiving order from: {config_path}")
        with open(config_path, 'r') as f:
             config_data = json.load(f)        
        return cls(channel=config_data['channel']) 


emergency_bot = NotificationBot.create_from_config("config.json")
print(f"New Bot Channel: {emergency_bot.channel}")