
import os
import sys
import subprocess
import time

def open_url(url):
    """
    Opens a URL in the default web browser, regardless of the operating system.
    
    Args:
        url (str): The URL to open.
    """
    if sys.platform == 'win32':
        # Windows command
        os.startfile(url)
    elif sys.platform == 'darwin':
        # macOS command
        subprocess.run(['open', url])
    else:
        # Linux command (xdg-open is the standard for opening files/URLs)
        subprocess.run(['xdg-open', url])

def open_file(file_path):
    """
    Opens a local file using the system's default program.
    
    Args:
        file_path (str): The full path to the file.
    """
    if not os.path.exists(file_path):
        print(f"Error: The file '{file_path}' was not found.")
        return

    if sys.platform == 'win32':
        # Windows command
        os.startfile(file_path)
    elif sys.platform == 'darwin':
        # macOS command
        subprocess.run(['open', file_path])
    else:
        # Linux command
        subprocess.run(['xdg-open', file_path])

if __name__ == "__main__":
    # --- The WOW Moment: Your Automated Morning Routine ---
    print("Good morning! Your digital butler is starting your day...")
    
    # 1. Open your project management dashboard in a browser.
    project_url = "https://trello.com/b/g7tX1P7I/daily-tasks"
    print(f"Opening your dashboard: {project_url}")
    open_url(project_url)
    
    # Optional: A brief pause to let the first app open.
    time.sleep(2)
    
    # 2. Open a local report file on your computer.
    # IMPORTANT: Replace this with an actual path on your machine!
    # Example for Windows: r"C:\Users\YourUser\Documents\Q4_Report.pdf"
    # Example for macOS/Linux: "/Users/YourUser/Documents/Q4_Report.pdf"
    report_path = r"C:\Users\ASUS\Desktop\python_book_6\Chapter_30\Q4_Report.pdf"
    print(f"Opening your local report: {report_path}")
    open_file(report_path)
    
    print("Your workday is ready. Have a productive day!")
