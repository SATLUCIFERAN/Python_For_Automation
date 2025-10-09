
def clean_text(text):
    """Removes whitespace and standardizes capitalization."""
    return text.strip().lower().capitalize()

def format_date(date_obj):
    """Formats a date object into a readable string."""
    return date_obj.strftime("%B %d, %Y")







