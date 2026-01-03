import speech_recognition as sr
import requests
import os
import json

# Function to convert speech from .wav file to text (Marathi to English)
def speech_to_text(wav_file_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(wav_file_path) as source:
        audio = recognizer.record(source)
    try:
        # Recognize speech using Google Web Speech API
        text = recognizer.recognize_google(audio, language='mr-IN')  # Marathi language code
        print("Transcription successful!")
        return text
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand the audio.")
        return None
    except sr.RequestError as e:
        print(f"Error with the speech recognition service: {e}")
        return None

# Function to convert points to a formal email using DeepSeek
def generate_formal_email(text_points):
    deepseek_api_url = "https://openrouter.ai/api/v1/chat/completions"  # DeepSeek API endpoint
    
    # Define the API key directly as a local variable
    api_key = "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" 

    if not api_key:
        print("API key not found. Please set the DEEPEEK_API_KEY.")
        return None

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional. Add your site URL for rankings (if needed)
        "X-Title": "<YOUR_SITE_NAME>",  # Optional. Add your site title (if needed)
    }

    # Construct the payload for the request
    payload = {
        "model": "deepseek/deepseek-r1-0528:free",  # Model name from DeepSeek documentation
        "messages": [
            {
                "role": "user",
                "content": f"Convert the following points into a formal, professional email:\n\n{text_points}\n\nThe email must be in paragraph format. Print only the email."
            }
        ],
    }

    try:
        # Send the POST request to DeepSeek API
        response = requests.post(deepseek_api_url, headers=headers, data=json.dumps(payload))

        if response.status_code == 200:
            email_content = response.json().get("choices")[0].get("message").get("content")
            return email_content
        else:
            print(f"Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error making request to DeepSeek: {e}")
        return None

# Function to save the email to a text file
def save_email_to_file(email_content, file_name="formal_email.txt"):
    try:
        with open(file_name, 'w', encoding='utf-8') as file:
            file.write(email_content)
        print(f"Email saved to {file_name}")
    except Exception as e:
        print(f"Error saving email to file: {e}")

def main():
    # Prompt the user for the file location
    wav_file_path = input("Please enter the file path of the .wav file: ")

    # Check if file exists
    if not os.path.exists(wav_file_path):
        print(f"Error: File not found at {wav_file_path}. Please check the file path and try again.")
        return

    # Convert speech to text (Marathi to English)
    text = speech_to_text(wav_file_path)
    if not text:
        return

    # Generate formal email from the points using DeepSeek
    email_content = generate_formal_email(text)
    if email_content:
        print("\nFormal Email Generated:\n")
        print(email_content)

        # Save the email to a .txt file
        save_email_to_file(email_content)
    else:
        print("Failed to generate the formal email.")

if __name__ == "__main__":
    main()
