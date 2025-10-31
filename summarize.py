import subprocess

def generate_meeting_summary(transcript_text):
    prompt = f"""
    You are an assistant that extracts structured meeting notes.
    From the following transcript, summarize key discussion points and extract action items.

    Transcript:
    {transcript_text}

    Format:
    ### Meeting Summary
    - Point 1
    - Point 2

    ### Action Items
    - [Assignee] Task description (Deadline if mentioned)
    """

    try:
        result = subprocess.run(
            ["ollama", "run", "llama3", prompt],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise Exception(result.stderr)

        return result.stdout.strip()

    except Exception as e:
        return f"❌ Error during summarization: {str(e)}"
