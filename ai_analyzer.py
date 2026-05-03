import os
from dotenv import load_dotenv
from google import genai
import enumerator 

# Load the hidden API key from the .env file
load_dotenv()

def run_vulnerability_scan():
    """Gathers system data and sends it to the AI for security analysis."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "[red]Error: GEMINI_API_KEY not found in .env file![/red]"

    # Initialize the Gemini client
    client = genai.Client(api_key=api_key)

    # Gather the live data using the enumerator you built earlier!
    os_data = enumerator.get_os_info()
    net_data = enumerator.get_network_info()
    proc_data = enumerator.get_running_processes()

    # Create the prompt instructing the AI what to do
    system_context = f"""
    Act as a Senior Cybersecurity Analyst. Review the following live system enumeration data:
    
    OS Info: {os_data}
    Network Info: {net_data}
    Top Processes: {proc_data}

    Provide a brief, 3-paragraph vulnerability report. 
    1. Summarize the system footprint.
    2. Highlight any potential security risks based on the running processes or network config.
    3. Provide an overall "Security Risk Score" out of 10 and one recommendation.
    Keep it professional, concise, and format it clearly.
    """

    try:
        # Send the data to Gemini 2.5 Flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=system_context,
        )
        return response.text
    except Exception as e:
        return f"[red]AI Analysis Failed: {e}[/red]"