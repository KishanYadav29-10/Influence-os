import os

# Real integration needs a LinkedIn app, OAuth 2.0 flow, and proper API calls.
# For local dev, we just simulate success.

def post_to_linkedin(text: str) -> tuple[bool, str]:
    """
    Return (ok, info). Replace with actual LinkedIn API call.
    """
    if os.getenv("LINKEDIN_DRY_RUN", "true").lower() == "true":
        return True, "DRY_RUN: simulated publish"
    # Implement your LinkedIn API call here (UGC Post API).
    return False, "LinkedIn API not configured"
