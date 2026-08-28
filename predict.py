import pickle
import librosa
import numpy as np
import sounddevice as sd
import soundfile as sf
import os

# Load trained model
with open("emotion_model.pkl", "rb") as f:
    model = pickle.load(f)


def predict_emotion():

    duration = 5
    sample_rate = 22050
    filename = "test.wav"

    print("Speak now...")

    audio = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    sf.write(filename, audio, sample_rate)

    print("Recording completed!")

    audio, sr = librosa.load(filename, sr=None)

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sr,
        n_mfcc=40
    )

    feature = np.mean(mfcc.T, axis=0)
    feature = feature.reshape(1, -1)

    prediction = model.predict(feature)

    emotion = prediction[0]

    print("Predicted Emotion:", emotion)

    # Delete temporary audio file
    if os.path.exists(filename):
        os.remove(filename)

    return emotion


if __name__ == "__main__":
    predict_emotion()
