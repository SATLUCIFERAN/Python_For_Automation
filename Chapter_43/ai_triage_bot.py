
import os
from openai import OpenAI

# --- 1. CONFIGURATION AND INITIALIZATION ---

# Check 1: Verify the key is set in the system environment
# The professional way to handle credentials is via environment variables.
if not os.getenv("OPENAI_API_KEY"):
    print("API key not found.")
    print("Please set your OPENAI_API_KEY environment variable and restart your terminal.")
    exit(1) # Exit the script if the key is missing

# Check 2: Initialize the client using the secure method
# The client automatically reads the OPENAI_API_KEY environment variable.
try:
    client = OpenAI()
    print("AI Client initialized successfully!")
except Exception as e:
    print(f"Error initializing OpenAI client: {e}")
    exit(1)


# --- 2. BOT STEP 1 & 2: THE CONJURATION FUNCTION ---

def generate_meeting_brief(raw_transcript: str) -> str:
    """
    Sends a raw, unstructured transcript to the GPT model and receives a 
    structured, professional executive brief based on the System Prompt.
    """
    
    # The System Prompt: Defining the AI's Professional Persona
    SYSTEM_INSTRUCTION = (
        "You are a highly efficient, executive-level personal assistant. "
        "Your task is to analyze the provided raw meeting transcript and distill it into a "
        "professional email summary. The email MUST contain three sections: "
        "1. **Decisions Made** 2. **Action Items** 3. **Open Questions**. "
        "Adopt a concise, formal tone suitable for a CEO's inbox."
    )
    
    print("\n[Status] Sending request to the AI... (Please wait)")
    
    try:
        # The AI Call: The Moment of Conjuration
        response = client.chat.completions.create(
            model="gpt-4o-mini", # The fast, cost-effective, and intelligent brain
            messages=[
                # Message 1: The Job Description (The Persona)
                {"role": "system", "content": SYSTEM_INSTRUCTION},
                # Message 2: The Data (The Raw Mess)
                {"role": "user", "content": raw_transcript}
            ],
            # Fine-tuning the spell for seriousness
            temperature=0.3 # Low temperature forces logic and rule-following over creativity.
        )
        
        # The Final Extraction: The Surgical Strike
        summary = response.choices[0].message.content.strip()
        
        return summary
    
    except Exception as e:
        return f"\nAI System Failure: Could not generate brief due to API error ({e})"


# --- 3. MASTER EXECUTION: THE TALLY ---

if __name__ == "__main__":
    
    # Imagine this is loaded from a file, a database, or an email body
    RAW_MEETING_TEXT = """
    We started the meeting by agreeing that the new marketing campaign, code-named 'Project
    Spark,' is going ahead, and **that's final**. Maria raised a concern about the landing page 
    copy, saying it needs to be more direct. **Action item for Ben: rewrite the landing page 
    copy by end of tomorrow.** We didn't get to the Q4 budget projection, though, as David 
    had to leave early. **Open question: Q4 budget projections need to be revisited.** We did, however, all agree that we need to outsource the social media monitoring, 
    so the **decision is to sign the contract with 'Vendora Services' immediately**. 
    Someone needs to notify the legal team about this. **Action item for Amy: inform legal 
    about Vendora contract by 3 PM today.**
    """

    print("-" * 50)
    print("Raw Input Text (90 minutes of chaos):")
    print(RAW_MEETING_TEXT)
    print("-" * 50)

    # Run the main function
    executive_brief = generate_meeting_brief(RAW_MEETING_TEXT)
    
    print("\n=================================================")
    print("The Scribe of the Morning Brief (AI-Generated)")
    print("=================================================")
    print(executive_brief)
    print("\n[Status] Brief generated and ready for executive review.")