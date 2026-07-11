# 🍅 Pomodoro Timer with Noise Alert

A Python-based **Pomodoro Timer** built using **Tkinter** that helps improve productivity by combining the Pomodoro Technique with **real-time ambient noise detection**. During focus sessions, the application monitors microphone input and alerts you whenever the surrounding noise exceeds a predefined threshold.

## ✨ Features

- ⏱️ Customizable focus and break durations
- ▶️ Start, Pause/Resume, Reset, and Restart controls
- 🔊 Real-time noise detection using your microphone
- 🚨 Audible alert when excessive noise is detected
- 📊 Distraction counter for each focus session
- 🔄 Automatic switching between Focus and Break sessions
- 💻 Cross-platform beep support (Windows/Linux)

## 🛠️ Technologies Used

- Python 3
- Tkinter (GUI)
- NumPy
- SoundDevice
- Threading

## 📂 Project Structure

```
pomodoro-main/
│── pomorado.py      # Main application
```

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/pomodoro-noise-alert.git
cd pomodoro-noise-alert
```

2. Install the required dependencies:

```bash
pip install numpy sounddevice
```

> **Note:** Tkinter is included with most Python installations.

## ▶️ Running the Application

```bash
python pomorado.py
```

## 📖 How It Works

1. Enter the desired **Focus** and **Break** durations (in minutes).
2. Click **Start** to begin the timer.
3. During focus sessions:
   - The microphone continuously monitors ambient sound.
   - If the detected noise exceeds the threshold:
     - A beep is played.
     - The distraction counter increases.
4. When the timer reaches zero:
   - The application automatically switches between **Focus** and **Break** sessions.
   - The distraction counter resets for the next focus session.

## 🎮 Controls

| Button | Function |
|---------|----------|
| Start | Starts the Pomodoro timer |
| Pause/Resume | Pauses or resumes the timer |
| Reset | Stops the timer and resets to the entered durations |
| Restart | Restarts the timer immediately using the current durations |

## 📌 Future Improvements

- Dark mode UI
- Session history and analytics
- Configurable noise sensitivity
- Desktop notifications
- Multiple alarm sounds
- Task management integration
- Long break support after multiple Pomodoro cycles

## 📄 License

This project is open source and available under the MIT License.

---

**Developed in Python using Tkinter to promote distraction-free and productive work sessions.**
