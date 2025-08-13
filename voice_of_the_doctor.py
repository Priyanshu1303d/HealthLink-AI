from gtts import gTTS
from dotenv import load_dotenv
import os
import elevenlabs
from elevenlabs.client import ElevenLabs
load_dotenv()

import subprocess
import platform

def text_to_speech_with_gtts_old(input_text , output_file_path):

    language = 'en'

    audio_obj = gTTS(
        text = input_text,
        lang= language,
        slow= False
    )

    audio_obj.save(output_file_path)
# text_to_speech_with_gtts_old("Hello my name is Dr. Amit Singh" , "doctor_output.mp3")


input_text = "Hello my name is Dr. Amit Singh"
ELEVENLABS_API_KEY = os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_eleven_labs_old(input_text, output_filepath):
    # This is the correct way to initialize the client
    client = ElevenLabs(api_key=os.environ.get("ELEVENLABS_API_KEY"))
    
    # Use the new method: client.text_to_speech.convert()
    audio_generator  = client.text_to_speech.convert(
        voice_id="lxYfHSkYm1EzQzGhdbfc",  # Replace with a specific voice ID
        model_id='eleven_turbo_v2',
        text=input_text,
    )
    
    with open(output_filepath, "wb") as f:
        for chunk in audio_generator:
            if chunk:
                f.write(chunk)
    
    print(f"Audio saved to {output_filepath}")
# text_to_speech_with_eleven_labs_old(input_text, "elevenLabs.mp3")



input_text = "Hello my name is Dr. Aria and this is the autoplay"
def text_to_speech_with_gtts(input_text , output_filepath):

    language = 'en'

    audio_obj = gTTS(
        text = input_text,
        lang= language,
        slow= False
    )

    audio_obj.save(output_filepath)
    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            # Use ffplay to play the mp3 file
            subprocess.run(['ffplay', '-nodisp', '-autoexit', output_filepath])
        elif os_name == "Linux":  # Linux
            # ffplay works on Linux too
            subprocess.run(['ffplay', '-nodisp', '-autoexit', output_filepath])
        else:
            raise OSError("Unsupported operating system")
    except FileNotFoundError:
        print("Error: ffplay was not found. Please ensure FFmpeg is installed and in your PATH.")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")

# text_to_speech_with_gtts(input_text , "gtts_testing_autoplay.mp3")



def text_to_speech_with_eleven_labs(input_text, output_filepath):
    # This is the correct way to initialize the client
    client = ElevenLabs(api_key=os.environ.get("ELEVENLABS_API_KEY"))
    
    # Use the new method: client.text_to_speech.convert()
    audio_generator  = client.text_to_speech.convert(
        voice_id="lxYfHSkYm1EzQzGhdbfc",  # Replace with a specific voice ID
        model_id='eleven_turbo_v2',
        text=input_text,
    )
    
    with open(output_filepath, "wb") as f:
        for chunk in audio_generator:
            if chunk:
                f.write(chunk)
    
    print(f"Audio saved to {output_filepath}")

    os_name = platform.system()
    try:
        if os_name == "Darwin":  # macOS
            subprocess.run(['afplay', output_filepath])
        elif os_name == "Windows":  # Windows
            subprocess.run(['ffplay', '-nodisp', '-autoexit', output_filepath])
        elif os_name == "Linux":  # Linux
            subprocess.run(['aplay', output_filepath])  # Alternative: use 'mpg123' or 'ffplay'
        else:
            raise OSError("Unsupported operating system")
    except Exception as e:
        print(f"An error occurred while trying to play the audio: {e}")


# text_to_speech_with_eleven_labs(input_text , "elevenlabs_autoplay.mp3")
