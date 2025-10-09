import requests
import json
import time

# --- CONFIGURATION ---
# The target endpoint for the running Flask server
API_URL = "http://127.0.0.1:5000/api/command" 

def send_command(command_query):
    """
    Sends a POST request to the robot API with the given query.
    """
    # 1. Construct the payload as expected by the Flask server
    payload = {'query': command_query}

    print(f"\n--- Sending Command: '{command_query}' ---")
    try:
        # 2. Send the POST request
        # The 'json=payload' automatically converts the Python dict into a JSON string 
        # for the network request body, which the Flask server expects.
        response = requests.post(API_URL, json=payload)
        
        # 3. Check the HTTP status code
        print(f"HTTP Status Code: {response.status_code}")

        # 4. Attempt to parse the JSON response
        try:
            data = response.json()
            print("Response JSON:")
            # This function formats the JSON output neatly for readability
            print(json.dumps(data, indent=4))
            
            # Optional: Check if the command was successful based on the API payload
            if data.get('status') == 'success':
                print(f"\n[BOT RESPONSE] SUCCESS: {data.get('response')}")
            elif data.get('status') == 'error':
                 print(f"\n[BOT RESPONSE] ERROR: {data.get('message')}")

        except requests.exceptions.JSONDecodeError:
            # Handle cases where the server returns non-JSON data (like the health check)
            print("Response Text (Non-JSON):")
            print(response.text)

    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Connection refused. Is the server (api_server.py) running in another terminal?")
    except Exception as e:
        print(f"\n[CRITICAL ERROR] An unexpected error occurred: {e}")


# --- TEST CASES ---

if __name__ == "__main__":
    # Test 1: Successful Command Execution (Time Check)
    send_command("Tell me the time")
    time.sleep(0.5) 

    # Test 2: Successful Command Execution (Memory Save - WRITE)
    send_command("Save a note that the server migration is complete")
    time.sleep(0.5) 

    # Test 3: Successful Command Execution (Read Notes - READ)
    send_command("Read my notes") 
    time.sleep(0.5) 

    # Test 4: Error Case (Empty Query - RESILIENCE)
    print("\n--- Running Resilience Test (Test 4: HTTP 400 Expected) ---") 
    send_command("") 
    # Added a final, longer pause to ensure the last network request completes 
    # and its output is printed before the script terminates.
    time.sleep(1) 

