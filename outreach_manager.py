<<<<<<< HEAD
<<<<<<< HEAD
"""Handles generating and sending emails using City and Company Name only."""
import random

import logging
import os
import subprocess
import re

# Import the new standalone function
from gemini_generator import generate_personalized_html 


EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z0-9]+$")

# Config
# TEMPLATE_FILE is now defined in gemini_generator.py
=======
=======
"""Handles generating and sending emails using City and Company Name only."""

>>>>>>> a723ab1 (v)
import logging
import os
import subprocess
import re

import google.generativeai as genai
from google.genai.types import Tool, UrlContext, GenerateContentConfig
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z0-9]+$")

# Config
TEMPLATE_FILE = "tone/template.html"
>>>>>>> 066d42c (working_kenda)

class OutreachManager:
    """Handles generating and sending emails using City and Company Name only."""

<<<<<<< HEAD
<<<<<<< HEAD
    def __init__(self,something=None):
        logging.info("Initialized OutreachManager (Lightweight Mode).")

    # The _generate_personalized_html method has been removed from this class.

    def _create_html_email_file(self, city, company_name, target_email):
        """
        Generates a personalized HTML email by calling the generation helper, 
        and then saves the content to a file.
        """
        
        # --- 1. Get HTML Content by calling the external function ---
        html_content = generate_personalized_html(city, company_name)
        
        if html_content is None:
            return None # Generation failed, message already printed

        # --- 2. Save File ---
        try:
            output_dir = "generated_email"
            os.makedirs(output_dir, exist_ok=True)

            # Sanitize filename
            safe_name = "".join(c for c in company_name if c.isalnum() or c in (' ', '_')).rstrip()
            file_name = f"outreach_{safe_name}_{target_email.split('@')[0]}.html"
            file_path = os.path.join(output_dir, file_name)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(html_content)

            logging.info(f"Generated email HTML: {file_path}")
            print(f"    ✓ HTML generated: {file_path}")
            return file_path

        except Exception as e:
            logging.error(f"File write error: {e}")
            print("    ❌ Could not save HTML file")
            return None
=======
    def __init__(self):
=======
    def __init__(self,something=None):
>>>>>>> a723ab1 (v)
        # No driver needed anymore
        logging.info("Initialized OutreachManager (Lightweight Mode).")

    def _create_html_email_file(self, city, company_name, target_email):
                """
                Generates a personalized HTML email by filling in a 'template.html'
                using Company Name and City. Creates a slight variant of the template
                while maintaining the same vibe.
                """
                
                # --- 1. Get API Key from Environment ---
                api_key = os.getenv("GEMINI_API_KEY")
                if not api_key:
                    logging.error("GEMINI_API_KEY not found in environment variables.")
                    print("    ❌ Missing GEMINI_API_KEY")
                    return None

                # --- 2. Load Template ---
                if not os.path.isfile(TEMPLATE_FILE):
                    logging.error(f"Missing {TEMPLATE_FILE}.")
                    print(f"    ⚠ Missing {TEMPLATE_FILE}")
                    return None
                    
                with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
                    html_template = f.read()

                # --- 3. Build Prompt ---
                email_prompt = f"""You are an HTML email personalization tool.

            Your task: Create a personalized variant of the HTML template below. Keep the same vibe and design, but make it slightly different. Fill in the provided information naturally.

            --- RECIPIENT INFORMATION ---
            Company Name is something like this , could be extra long , so fix that "{company_name}"
            City: {city}

            --- HTML TEMPLATE ---
            {html_template}

      --- INSTRUCTIONS ---
      1. Return the complete HTML code with no markdown formatting (no ```html``` wrappers).
      2. Keep the design, tone, and overall structure identical to the template, but lightly personalize it using the information I’ve provided.
      3. Make subtle variations to the content/copy while keeping the message practical and straightforward. Rephrase where needed, adjust wording, but keep the same minimal vibe.
      4. This is an email to a website studio, so keep the tone simple and realistic. Do NOT exaggerate their work, praise them too much, or act like I’ve been following them. Just a clean, direct, practical tone showing that I have a straightforward collaboration proposal.
      5. The overall tone should be minimal, practical, and slightly boring on purpose — no hype or dramatic expressions. Keep it confident and clear, reflecting that I’m good at what I do and open to collaborating if it makes sense.
      6. Do NOT add ```html``` markers or code fences.
      7. Return only the modified HTML content.
            
            
            """

                # --- 4. Call Gemini ---
                try:
                    genai.configure(api_key=api_key)
                    model = genai.GenerativeModel(model_name="gemini-2.5-flash")

                    response = model.generate_content(email_prompt)
                    html_content = response.text.strip()

                    # Cleanup markdown if Gemini adds it
                    if html_content.startswith("```html"):
                        html_content = html_content.split("```html")[1]
                    if html_content.endswith("```"):
                        html_content = html_content.rsplit("```", 1)[0]
                    
                    html_content = html_content.strip()

                except Exception as e:
                    logging.error(f"Gemini API error: {e}")
                    print(f"    ❌ Gemini API error: {e}")
                    return None

                # --- 5. Save File ---
                try:
                    output_dir = "generated_email"
                    os.makedirs(output_dir, exist_ok=True)

                    # Sanitize filename
                    safe_name = "".join(c for c in company_name if c.isalnum() or c in (' ', '_')).rstrip()
                    file_name = f"outreach_{safe_name}_{target_email.split('@')[0]}.html"
                    file_path = os.path.join(output_dir, file_name)

                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(html_content)

                    logging.info(f"Generated email HTML: {file_path}")
                    print(f"    ✓ HTML generated: {file_path}")
                    return file_path

                except Exception as e:
                    logging.error(f"File write error: {e}")
                    print("    ❌ Could not save HTML file")
                    return None
>>>>>>> 066d42c (working_kenda)

    def _send_email_cli(self, target_email, html_file):
        """Sends the email via send_email.py CLI."""
        if not html_file or not os.path.isfile(html_file):
            print("    ✗ Email not sent (HTML file missing).")
            return False

        try:
<<<<<<< HEAD
            # subject = [
            #     "Full-Stack Developer",
            #     "Developer",
            #     "Developer — Application",
            #     "Developer Position",
            #     "Developer Opportunity",
            #     "Software Developer",
            #     "Job Inquiry",
            #     "Application",
            #     "Developer — Available",
            #     "Open to Developer Role",
            # ]
            subject = [
                "Quick intro...",
                "Just introducing myself...",
                "Sharing a quick intro...",
                "A quick note...",
                "Just a short intro...",
                "Quick hello...",
                "Reaching out...",
                "Intro...",
                "A quick message...",
                "Just saying hi...",
            ]

            # Run local CLI sender
            result = subprocess.run(
                ["python3", "send_email.py", target_email, random.choice(subject), html_file],
=======
            subject = f"Partnership opportunity with your team"
            
            # Run local CLI sender
            result = subprocess.run(
                ["python3", "send_email.py", target_email, subject, html_file],
>>>>>>> 066d42c (working_kenda)
                capture_output=True,
                text=True
            )

            if result.returncode == 0:
                print(f"    ✓ Email sent to {target_email}")
                logging.info(f"Email sent to {target_email}")
                return True
            else:
                print(f"    ✗ Email failed for {target_email}")
                logging.error(f"CLI Stderr: {result.stderr}")
                return False

        except Exception as e:
            logging.error(f"Error calling send_email.py: {e}")
            return False

<<<<<<< HEAD
<<<<<<< HEAD
    def process_outreach(self, company_name, target_email, city):
        """Orchestrates the outreach."""
        print(f"  → Email Sending: {company_name} in {city} , {target_email}...")

        # 1. Create HTML (Now calls the imported function)
=======
    def _email_already_sent(self, email_address):
        """Check if email was already logged (sent before)."""
        try:
            with open(EMAIL_LOG_FILE, 'r') as f:
                sent_emails = f.read().splitlines()
            return email_address in sent_emails
        except FileNotFoundError:
            # Log file doesn't exist yet, so nothing was sent
            return False
=======
>>>>>>> a723ab1 (v)



    def process_outreach(self, company_name, target_email, city):
        """Orchestrates the outreach."""
        print(f"  → Email Sending: {company_name} in {city} , {target_email}...")



        # 1. Create HTML (Simple Replacement)
>>>>>>> 066d42c (working_kenda)
        html_file = self._create_html_email_file(city, company_name, target_email)

        # 2. Send Email (CLI)
        if html_file:
            sent = self._send_email_cli(target_email, html_file)

            # 3. Log if successful
            if sent:
<<<<<<< HEAD
<<<<<<< HEAD
=======
                self._append_email_to_file(target_email)
>>>>>>> 066d42c (working_kenda)
=======
>>>>>>> a723ab1 (v)
                print(f"    ✅ Email sent and logged: {target_email}")
                return True

        print(f"    ❌ Email NOT sent: {target_email}")
        return False


if __name__ == "__main__":
    # === TEST RUNNER ===
    # Ensure you have run: export GEMINI_API_KEY="your_key_here"
    
    print("\n=== OutreachManager Lightweight Test ===\n")

    outreach = OutreachManager()

    # Test Data
    test_company_name = "Ventive Software"
<<<<<<< HEAD
<<<<<<< HEAD
    test_city = "Boise Idaho"
    test_email = "suajraika5sr@gmail.com" 

    success = outreach.process_outreach(
        company_name=test_company_name,
        city=test_city,
        target_email=test_email,
    )
    print(f"\nResult of process_outreach: {'SUCCESS' if success else 'FAILURE'}")
=======
    test_city = "Edmonton"
    test_website_url = "https://www.getventive.com/"
=======
    test_city = "Boise Idaho"
    # test_website_url = "https://www.getventive.com/" # Removed unused variable
>>>>>>> a723ab1 (v)
    test_email = "suajraika5sr@gmail.com" 

    success = outreach.process_outreach(
        company_name=test_company_name,
        city=test_city,
        target_email=test_email,
<<<<<<< HEAD
        website=test_website_url
    )
>>>>>>> 066d42c (working_kenda)
=======
        # Removed website=test_website_url to match function signature
    )
    print(f"\nResult of process_outreach: {'SUCCESS' if success else 'FAILURE'}")
>>>>>>> a723ab1 (v)
