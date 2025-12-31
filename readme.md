# 📸 Webcam Effects & Recording Tool
## 🚀 Features

* **Smart Recording:** Record video clips (`.mp4`) efficiently without crashing your memory.
* **Split View (X-Mode):** See 4 different versions of your webcam feed simultaneously.
* **Live Filters:** Switch between Grayscale, HSV (Heatmap), and Standard Color instantly.
* **Rotation:** Rotate the camera 90°, 180°, or 270° if your camera is mounted sideways.
* **Snapshots:** Press a button to save the current frame as a `.jpg`.

## 🛠️ What You Need

To run this, you just need Python and these two libraries:

* Python 3.x
* `opencv-python` (for the vision tools)
* `numpy` (for matrix math)

## 📦 How to Install

1.  **Clone or Download** this folder.
2.  Open your terminal/command prompt in the folder.
3.  Install the requirements:
    ```bash
    pip install opencv-python numpy
    ```

## 🎮 Controls

Click on the video window to focus it, then use these keys:

| Key | Function | Notes |
| :--- | :--- | :--- |
| **`s`** | **Record Video** | Starts/Stops recording. Saved in `assets/results`. |
| **`c`** | **Take Photo** | Saves a snapshot to `assets/results`. |
| **`x`** | **X-Mode** | Shows the "Split View" (4 screens). |
| **`r`** | **Rotate** | Rotates the camera 90° clockwise. |
| **`g`** | **Grayscale** | Switches to B&W mode. |
| **`h`** | **HSV Mode** | Switches to color-map mode. |
| **`z`** | **Reset** | Goes back to normal view. |
| **`q`** | **Quit** | Closes the app safely. |

## 📂 Where are my files?

The program automatically creates folders so you don't have to:
* **`main.py`**: The code.
* **`assets/results/`**: All your photos and videos will appear here.

## 📝 Developer Notes

* **Video Format:** I used the `mp4v` codec because it's compatible with most modern players.
* **Memory Usage:** The recorder writes directly to the disk frame-by-frame, so you can record long videos without running out of RAM.