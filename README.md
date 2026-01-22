# PyTube-Extreme

PyTube-Extreme is a graphical user interface (GUI) application for downloading videos and audio from YouTube. Built with Python using the `customtkinter` library for a modern look and feel, and powered by `yt-dlp` for robust downloading capabilities.

## Features

-   **Modern UI**: A clean and simple dark-themed interface.
-   **Video & Audio Downloads**: Download content in various formats.
-   **Multiple Quality Options**:
    -   Video: Best Quality, Full HD 1080p, HD 720p (MP4).
    -   Audio: High-quality MP3 (320kbps) and M4A.
-   **Convenient URL Pasting**: A "Paste" button to instantly insert a link from your clipboard.
-   **Custom Download Location**: Easily change the directory where your files are saved.
-   **Responsive**: The download process runs in a separate thread to prevent the application from freezing.
-   **User Notifications**: Get clear alerts upon download completion or in case of an error.

## Requirements

-   Python 3
-   `customtkinter`
-   `yt-dlp`
-   `pyperclip`
-   **FFmpeg**: Required for merging video and audio streams and for audio file conversion.

## Installation

1.  **Clone the repository:**
    ```sh
    git clone https://github.com/rifatsh3ikh/pytube-extreme.git
    cd pytube-extreme
    ```

2.  **Install Python packages:**
    ```sh
    pip install customtkinter yt-dlp pyperclip
    ```

3.  **Install FFmpeg:**
    You must have FFmpeg installed and accessible in your system's PATH. This is essential for merging video with audio for high-quality formats and for converting audio files. You can download it from the [official FFmpeg website](https://ffmpeg.org/download.html).

## How to Use

1.  **Run the application:**
    ```sh
    python main.py
    ```

2.  Paste a YouTube link into the input field or use the **Paste** button.

3.  Select your desired output format from the dropdown menu (e.g., "Full HD 1080p (MP4)" or "MP3 (320kbps)").

4.  (Optional) Click **Change Location** to choose a different save directory. The default is your user's `Downloads` folder.

5.  Click the **START DOWNLOAD** button.

6.  Wait for the confirmation message indicating that the download is complete.

## 🤝 Contributing

Contributions are welcome!
To contribute:

Fork the project

Create a feature branch (git checkout -b feature/your‑idea)

Commit your changes (git commit -m "Add feature")

Push to your branch (git push)

Open a Pull Request

## 📬 Contact

Maintained by rifatsh3ikh
