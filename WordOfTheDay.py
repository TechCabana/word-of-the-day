import os
import requests
from twilio.rest import Client
import logging
from datetime import datetime

# Set up logging
logging.basicConfig(
    filename='word_of_day.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# --- Configuration ---
WORDNIK_API_KEY = os.getenv("WORDNIK_API_KEY", "YOUR_WORDNIK_API_KEY")
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "YOUR_TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER", "+XXXXXXXXXX")
MY_PHONE_NUMBER = os.getenv("MY_PHONE_NUMBER", "+XXXXXXXXXX")

def get_word_of_the_day():
    """Fetches the word of the day from the Wordnik API."""
    api_url = f"https://api.wordnik.com/v4/words.json/wordOfTheDay?api_key={WORDNIK_API_KEY}"
    
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        word = data.get("word", "N/A")
        
        # Get the first definition
        definitions = data.get("definitions", [])
        if definitions:
            definition = definitions[0].get("text", "No definition found.")
        else:
            definition = "No definition found."
        
        # Get the first example - try both 'examples' and 'note' fields
        examples = data.get("examples", [])
        example = "No example found."
        
        if examples:
            example = examples[0].get("text", "No example found.")
        elif data.get("note"):
            # Sometimes examples are in the 'note' field
            example = data.get("note")
        
        logging.info(f"Successfully fetched word: {word}")
        return word, definition, example
        
    except requests.exceptions.Timeout:
        logging.error("Request to Wordnik API timed out")
        return None, None, None
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching from Wordnik: {e}")
        return None, None, None
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return None, None, None

def send_sms(message_body):
    """Sends the message using the Twilio API."""
    try:
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=message_body,
            from_=TWILIO_PHONE_NUMBER,
            to=MY_PHONE_NUMBER
        )
        logging.info(f"Message sent successfully! SID: {message.sid}")
        print(f"Message sent successfully! SID: {message.sid}")
        return True
    except Exception as e:
        logging.error(f"Error sending SMS via Twilio: {e}")
        print(f"Error sending SMS via Twilio: {e}")
        return False

def main():
    """Main function to coordinate fetching word and sending SMS."""
    logging.info("Starting Word of the Day script")
    
    # Validate configuration
    if WORDNIK_API_KEY == "YOUR_WORDNIK_API_KEY" or not WORDNIK_API_KEY:
        logging.error("Wordnik API key not configured")
        print("Error: Please configure your Wordnik API key")
        return
    
    if TWILIO_ACCOUNT_SID.startswith("ACxxxxx") or not TWILIO_ACCOUNT_SID:
        logging.error("Twilio credentials not configured")
        print("Error: Please configure your Twilio credentials")
        return
    
    # Fetch word of the day
    word, definition, example = get_word_of_the_day()
    
    if word and definition:
        # Clean up the definition (remove HTML tags if any)
        definition = definition.replace("<i>", "").replace("</i>", "").replace("<b>", "").replace("</b>", "")
        example = example.replace("<i>", "").replace("</i>", "").replace("<b>", "").replace("</b>", "")
        
        # Format the message - keep it concise for SMS
        message = (
            f"📚 Word of the Day: {word.upper()}\n\n"
            f"Definition: {definition}\n\n"
            f"Example: \"{example}\""
        )
        
        # Ensure message isn't too long (SMS limit is 1600 characters)
        if len(message) > 1500:
            # Truncate example if message is too long
            available_chars = 1500 - len(f"📚 Word of the Day: {word.upper()}\n\nDefinition: {definition}\n\nExample: \"...\"")
            if available_chars > 10:
                example = example[:available_chars-3] + "..."
            else:
                example = "See full example online."
            
            message = (
                f"📚 Word of the Day: {word.upper()}\n\n"
                f"Definition: {definition}\n\n"
                f"Example: \"{example}\""
            )
        
        success = send_sms(message)
        if success:
            logging.info("Word of the day sent successfully")
        else:
            logging.error("Failed to send word of the day")
    else:
        error_msg = "Could not retrieve the word of the day today. Please check the logs."
        logging.error("Could not retrieve word of the day")
        send_sms(error_msg)  # Send error notification

if __name__ == "__main__":
    main()