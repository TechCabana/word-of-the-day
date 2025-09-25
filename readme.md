# Daily Word of the Day SMS - Complete Setup Guide

This was a project where I just wanted to get the word-of-the-day and have that sent to my phone! The following guide shows how you can set this up on your local machine to run and schedule. 

Note: This project makes use of a free API using Wordnik.com to get the 'word of the day'. In addition uses the service like Twilio to send and program SMS messages. 

It's worth noting that Twilio is a paid service with a free trail/pricing tier. 

This guide covers two deployment options: running directly in VS Code for development/testing, or setting up automated daily delivery using Windows Task Scheduler.

## 📋 Prerequisites

Before you begin, you'll need:

- **Windows PC**
- **Python 3.6+** installed on your computer
- **Visual Studio Code** (for development option)
- **Active internet connection**
- **Mobile phone** capable of receiving SMS
- **Credit card** (for Twilio account - minimal charges apply)

## 🔧 Step 1: Install Python and Dependencies

### Install Python
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, **check "Add Python to PATH"**
3. Verify installation by opening Command Prompt and typing:
   ```cmd
   python --version
   ```

### Install Required Libraries
Open Command Prompt and run:
```cmd
pip install requests twilio
```

## 🔑 Step 2: Get Your API Keys

### Wordnik API Key (Free)
1. Visit [Wordnik.com](https://www.wordnik.com/)
2. Click **"Sign Up"** and create a free account
3. Go to **"API"** section in your account dashboard
4. Click **"Request API Key"**
5. Fill out the form (purpose: "Personal word learning app")
6. Copy your API key once approved (usually instant)

### Twilio Account Setup
1. Visit [Twilio.com](https://www.twilio.com/)
2. Click **"Try Twilio Free"** and sign up
3. Verify your email and phone number
4. In the Twilio Console, note down:
   - **Account SID** (starts with "AC")
   - **Auth Token** (click the eye icon to reveal)
5. Get a phone number:
   - Go to **Phone Numbers → Manage → Buy a number**
   - Choose a number from any/your country

## 📁 Step 3: Download and Configure the Script

### Download and Configure
1. Create a folder for your project (e.g., `C:\WordOfTheDay\` or `word-of-day-sms\`)
2. Download the Python script (`word_of_day.py`) to this folder
3. Open the script in your preferred text editor (Notepad, VS Code, etc.)

### Configure Your Credentials in the Script
Replace the following placeholder values directly in `word_of_day.py`:

```python
# --- Configuration (Replace with your actual values) ---
WORDNIK_API_KEY = "your_wordnik_api_key_here"
TWILIO_ACCOUNT_SID = "your_twilio_account_sid_here"  
TWILIO_AUTH_TOKEN = "your_twilio_auth_token_here"
TWILIO_PHONE_NUMBER = "+XXXXXXXXX"  # Your Twilio number
MY_PHONE_NUMBER = "+XXXXXXXXX"      # Your personal phone number
```

**Important Notes:**
- Include country codes in phone numbers (e.g., `+1` for US/Canada)
- Keep quotes around the values
- Save the file after making changes

---

# 🎯 Deployment Option 1: VS Code Development Setup

Perfect for testing, development, and manual runs.

## Install VS Code and Extensions

### Install VS Code
1. Download from [code.visualstudio.com](https://code.visualstudio.com/)
2. Install with default settings

### Install Python Extension
1. Open VS Code
2. Press `Ctrl+Shift+X` to open Extensions
3. Search for "Python" by Microsoft and install
4. Also install "Python Debugger" extension

## Set Up Your Project in VS Code

### Open Project Folder
1. Open VS Code
2. Go to **File → Open Folder** and select your project folder
3. Your folder structure should look like:
   ```
   word-of-day-sms/
   ├── word_of_day.py
   └── (log files will be created here)
   ```

### Select Python Interpreter
1. Press `Ctrl+Shift+P` to open Command Palette
2. Type "Python: Select Interpreter"
3. Choose your Python installation

### Create Virtual Environment (Recommended)
1. Open VS Code terminal: **Terminal → New Terminal** or `Ctrl+``
2. Create virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate virtual environment:
   ```bash
   venv\Scripts\activate
   ```
4. You should see `(venv)` in your terminal prompt
5. Install dependencies:
   ```bash
   pip install requests twilio
   ```

## Test and Run in VS Code

### Method 1: Run Button
1. Open `word_of_day.py` in VS Code
2. Make sure virtual environment is activated
3. Click the **▶️ Run Python File** button in the top-right corner
4. Check the terminal output and your phone for the SMS

### Method 2: Terminal Command
1. In VS Code terminal (with venv activated):
   ```bash
   python word_of_day.py
   ```

### Method 3: Debug Mode
1. Set breakpoints by clicking left of line numbers
2. Press `F5` to start debugging
3. Use `F10` (step over), `F11` (step into) to debug through code

### VS Code Development Tips
- **View logs**: The script creates `word_of_day.log` in your project folder
- **Quick test**: Comment out `send_sms(final_message)` and add `print(final_message)` to test without sending SMS
- **Terminal shortcuts**: 
  - `Ctrl+`` ` - Toggle terminal
  - `Ctrl+C` - Stop running script

---

# 🕐 Deployment Option 2: Windows Task Scheduler Automation

Perfect for daily automated delivery.

## Test the Script First

### Manual Test Run
1. Open Command Prompt
2. Navigate to your script folder:
   ```cmd
   cd C:\WordOfTheDay\
   ```
3. Run the script:
   ```cmd
   python word_of_day.py
   ```
4. You should see a success message and receive an SMS within a few seconds

## Set Up Daily Automation with Task Scheduler

### Using Task Scheduler

1. **Open Task Scheduler**
   - Press `Win + R`, type `taskschd.msc`, press Enter
   - Or search "Task Scheduler" in the Start menu

2. **Create Basic Task**
   - Click **"Create Basic Task..."** in the right panel
   - Name: `Daily Word SMS`
   - Description: `Send daily word of the day via SMS`
   - Click **Next**

3. **Set Trigger**
   - Select **"Daily"**
   - Choose your preferred time (e.g., 8:00 AM)
   - Click **Next**

4. **Set Action**
   - Select **"Start a program"**
   - **Program/script**: `python`
   - **Arguments**: `word_of_day.py`
   - **Start in**: `C:\WordOfTheDay\` (your script folder path)
   - Click **Next**, then **Finish**

### Change Delivery Time (Task Scheduler)

1. Open Task Scheduler
2. Find your "Daily Word SMS" task
3. Right-click → Properties
4. Go to "Triggers" tab
5. Edit the daily trigger time


## Monitor Your Automated Setup

### Check Task Scheduler
1. Open Task Scheduler
2. Find your "Daily Word SMS" task
3. Check the **"Last Run Result"** (should be 0x0 for success)
4. View **"History"** tab for detailed execution logs

### Check Script Logs
- The script creates `word_of_day.log` in your script folder
- Check this file if messages stop coming or for troubleshooting
- Log entries show timestamps and success/error messages

### Verify Daily Operation
- You should receive an SMS at your scheduled time each day
- If you miss a day, check the Task Scheduler history and log file
- Test the task manually by right-clicking it and selecting "Run"

---

# 🔧 Customization and Maintenance

## Customize Your Messages

Edit the message formatting section in `word_of_day.py`:
```python
final_message = (
    f"📚 Word of the Day: {word.capitalize()}\n\n"
    f"Meaning: {definition}\n\n"
    f"Example: \"{example}\""
)
```

You can:
- Change the emoji or remove it
- Modify the text format
- Add additional information
- Shorten the message for SMS limits


---

# 🎉 Example SMS Message

Once set up, you'll receive a daily SMS like this:
```
📚 Word of the Day: SERENDIPITY

Meaning: The occurrence of events by chance in a happy way.

Example: "The serendipity of meeting her old friend at the airport made her day brighter."
```
