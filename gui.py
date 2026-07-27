import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from predict import predict_emotion

# -----------------------
# Record Voice
# -----------------------
def record_voice():
    try:
        status.config(text="🎙️ Recording...", fg="#facc15")
        root.update()

        emotion = predict_emotion()

        emotion = emotion.lower()

        colors = {
            "happy": "#22c55e",
            "sad": "#3b82f6",
            "angry": "#ef4444",
            "fearful": "#f97316",
            "disgust": "#a855f7",
            "surprised": "#eab308",
            "neutral": "#ffffff",
            "calm": "#06b6d4"
        }

        status.config(text="✅ Prediction Complete", fg="#22c55e")

        emotion_result.config(
            text=emotion.upper(),
            fg=colors.get(emotion, "white")
        )

        confidence.config(text="Prediction Successful")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# -----------------------
# Clock
# -----------------------
def update_clock():
    current = datetime.now().strftime("%d %b %Y   %I:%M:%S %p")
    clock.config(text=current)
    root.after(1000, update_clock)


# -----------------------
# Window
# -----------------------
root = tk.Tk()
root.title("Voice Emotion Recognition AI")
root.geometry("820x650")
root.configure(bg="#0f172a")
root.resizable(False, False)


# -----------------------
# Title
# -----------------------
title = tk.Label(
    root,
    text="🎤 Voice Emotion Recognition AI",
    font=("Segoe UI", 28, "bold"),
    fg="#38bdf8",
    bg="#0f172a"
)
title.pack(pady=15)


# -----------------------
# Clock
# -----------------------
clock = tk.Label(
    root,
    text="",
    font=("Segoe UI",12),
    fg="white",
    bg="#0f172a"
)
clock.pack()

update_clock()


# -----------------------
# Status
# -----------------------
status = tk.Label(
    root,
    text="🟢 Ready",
    font=("Segoe UI",16,"bold"),
    fg="#22c55e",
    bg="#0f172a"
)
status.pack(pady=15)


# -----------------------
# Record Button
# -----------------------
record_btn = tk.Button(
    root,
    text="🎙️ Record Voice",
    font=("Segoe UI",18,"bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    padx=30,
    pady=15,
    cursor="hand2",
    command=record_voice
)
record_btn.pack(pady=25)


# -----------------------
# Emotion Title
# -----------------------
emotion_title = tk.Label(
    root,
    text="🎭 Predicted Emotion",
    font=("Segoe UI",22,"bold"),
    fg="#facc15",
    bg="#0f172a"
)
emotion_title.pack(pady=10)


# -----------------------
# Emotion Result
# -----------------------
emotion_result = tk.Label(
    root,
    text="Waiting...",
    font=("Segoe UI",34,"bold"),
    fg="white",
    bg="#0f172a"
)
emotion_result.pack(pady=10)


# -----------------------
# Confidence
# -----------------------
confidence = tk.Label(
    root,
    text="Prediction Status",
    font=("Segoe UI",15),
    fg="white",
    bg="#0f172a"
)
confidence.pack(pady=10)


# -----------------------
# Exit Button
# -----------------------
exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Segoe UI",14,"bold"),
    bg="#dc2626",
    fg="white",
    relief="flat",
    padx=20,
    pady=8,
    cursor="hand2",
    command=root.destroy
)
exit_btn.pack(pady=30)


root.mainloop()