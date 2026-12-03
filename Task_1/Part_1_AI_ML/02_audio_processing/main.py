
import whisper


model = whisper.load_model("tiny")


audio = input("Enter audio file name: ")


result = model.transcribe(audio, fp16=False)


print("Transcription:", result["text"])
