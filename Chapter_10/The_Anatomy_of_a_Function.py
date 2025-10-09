
import os
import datetime

# This function is our "Smart File Processor" assistant.

def process_file_into_dated_folder(project_name, file_name):   
    
    today_date_str = datetime.date.today().strftime("%Y-%m-%d")   
    base_path = "C:\\Users\\ASUS\\Desktop\\AutomationProjects"
    dated_folder_path = os.path.join(base_path, project_name, today_date_str)    
    os.makedirs(dated_folder_path, exist_ok=True)   
    full_file_path = os.path.join(dated_folder_path, file_name)   
    return full_file_path

# --- Now, let's CALL our function multiple times! ---

print("Initializing file processing...")

# Call 1: Process a file for the "Book Writing" project

book_file_path =\
process_file_into_dated_folder("Book_Writing", "chapter_1_draft.md")
print(f"Created path for book chapter: {book_file_path}")

# Call 2: Process a file for a "Report Generation" project

report_file_path =\
process_file_into_dated_folder("Report_Generation", "daily_summary.csv")
print(f"Created path for report: {report_file_path}")

# Call 3: Process a file for a "Research Notes" project

research_file_path =\
process_file_into_dated_folder("Research_Notes", "topic_X_notes.txt")
print(f"Created path for research notes: {research_file_path}")

print("\nAll files processed! You can find them organized neatly.")