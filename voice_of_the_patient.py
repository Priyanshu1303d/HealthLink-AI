import speech_recognition as sr
from pydub import AudioSegment
import logging 
from io import BytesIO
from groq import Groq
from dotenv import load_dotenv

load_dotenv()


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def record_audio_simple(file_path , timeout = 20 , phrase_limit = None):
    """
    Simplified function to record audio from the microphone and save it as an MP3 file.

    Args:
    file_path (str): Path to save the recorded audio file.
    timeout (int): Maximum time to wait for a phrase to start (in seconds).
    phrase_time_lfimit (int): Maximum time for the phrase to be recorded (in seconds).
    """
    recognizer = sr.Recognizer()

    try:
      with sr.Microphone() as source:
        logging.info('Adjusting for ambient noises....')
        recognizer.adjust_for_ambient_noise(source , duration = 1)
        logging.info("Start Speaking now...")

        #Record the Audio
        audio_data = recognizer.listen(source=source , timeout=timeout , phrase_time_limit= phrase_limit)
        logging.info("Recording Complete")

        #convert recorded audio to mp3 file 
        wav_data = audio_data.get_wav_data()
        audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
        audio_segment.export(file_path , format = "mp3" , bitrate = '128k')

        logging.info(f"Audio saved to {file_path}")

    except Exception as e:
        logging.error(f'An error occured : {e}')

# audio_filepath = "voice_of_the_patient.mp3"
# record_audio_simple(file_path= audio_filepath)

  #stt_model = "whisper-large-v3"
def generate_transcription(model , audio_filepath):
  client = Groq()

  audio_file = open(audio_filepath , "rb")
  transcription = client.audio.transcriptions.create(
    model= model,
    file= audio_file,
    language= 'en'
  )

  return transcription.text