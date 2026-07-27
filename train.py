import os
import pickle
import librosa
import numpy as np

dataset_path = "dataset"

# Emotion mapping
emotion_map = {
    "01": "neutral",
    "02": "calm",
    "03": "happy",
    "04": "sad",
    "05": "angry",
    "06": "fearful",
    "07": "disgust",
    "08": "surprised"
}

X = []
y = []

def extract_feature(file_name):
    audio, sample_rate = librosa.load(file_name, sr=None)

    mfcc = librosa.feature.mfcc(
        y=audio,
        sr=sample_rate,
        n_mfcc=40
    )

    return np.mean(mfcc.T, axis=0)

for root, dirs, files in os.walk(dataset_path):
    for file in files:
        if file.endswith(".wav"):
            file_path = os.path.join(root, file)

            # Emotion code is the 3rd part of filename
            emotion_code = file.split("-")[2]

            feature = extract_feature(file_path)

            X.append(feature)
            y.append(emotion_map[emotion_code])

print("Features extracted:", len(X))
print("Labels:", len(y))
print("Feature shape:", X[0].shape)
print("First emotion:", y[0])

# Save features
with open("features.pkl", "wb") as f:
    pickle.dump((X, y), f)

print("Features saved successfully!")  #this train.py