import customtkinter as ctk
from tkinter import filedialog, messagebox
import yt_dlp
import threading
import os
import pyperclip 

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

class YouTubeDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("Pytube Extreme")
        self.root.geometry("600x450")
        
        self.download_path = os.path.expanduser("~/Downloads")

        try:
            self.root.iconbitmap("logo.ico")
        except:
            pass

        self.formats = {
            "Best Quality (MP4)": {"format": "bestvideo+bestaudio/best", "is_audio": False},
            "Full HD 1080p (MP4)": {"format": "bestvideo[height<=1080]+bestaudio/best", "is_audio": False},
            "HD 720p (MP4)": {"format": "bestvideo[height<=720]+bestaudio/best", "is_audio": False},
            "MP3 (320kbps)": {"format": "bestaudio/best", "proc": "mp3", "is_audio": True, "br": "320"},
            "M4A (Apple)": {"format": "bestaudio[ext=m4a]/best", "proc": "m4a", "is_audio": True, "br": "192"},
        }


        self.setup_ui()

    def setup_ui(self):
        self.main_frame = ctk.CTkFrame(self.root, fg_color="transparent")
        self.main_frame.pack(pady=30, padx=30, fill="both", expand=True)

        ctk.CTkLabel(self.main_frame, text="Video & Audio Downloader", font=("Arial", 26, "bold")).pack(pady=(0, 20))

        # URL
        url_row = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        url_row.pack(fill="x", pady=10)
        
        self.url_input = ctk.CTkEntry(url_row, placeholder_text="Paste link here...", height=40)
        self.url_input.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(url_row, text="Paste", width=70, height=40, command=self.paste_action).pack(side="right")

        # Dropdown
        ctk.CTkLabel(self.main_frame, text="Select Format:").pack(pady=(15, 0), anchor="w")
        self.format_select = ctk.CTkComboBox(self.main_frame, values=list(self.formats.keys()), width=540)
        self.format_select.set("Best Quality (MP4)")
        self.format_select.pack(pady=5)

        # Folder Selection
        self.folder_info = ctk.CTkLabel(self.main_frame, text=f"Saving to: {self.download_path}", text_color="gray")
        self.folder_info.pack(pady=(15, 5))
        ctk.CTkButton(self.main_frame, text="Change Location", command=self.change_folder, fg_color="gray30", width=150).pack()

        # Start Button
        self.start_btn = ctk.CTkButton(self.main_frame, text="START DOWNLOAD", command=self.begin_download, 
                                    font=("Arial", 16, "bold"), height=50, width=280)
        self.start_btn.pack(pady=30)

    def paste_action(self):
        self.url_input.delete(0, 'end')
        self.url_input.insert(0, pyperclip.paste())

    def change_folder(self):
        if new_path := filedialog.askdirectory():
            self.download_path = new_path
            self.folder_info.configure(text=f"Saving to: {new_path}")

    def download_logic(self, url, options):
        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                ydl.download([url])
            messagebox.showinfo("Done", "Download complete!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed: {str(e)}")
        finally:
            self.root.after(0, lambda: self.start_btn.configure(state="normal"))

    def begin_download(self):
        link = self.url_input.get().strip()
        if not link: 
            return messagebox.showwarning("Empty URL", "Please paste a link first!")

        config = self.formats[self.format_select.get()]
        
        dl_opts = {
            'format': config['format'],
            'outtmpl': os.path.join(self.download_path, '%(title)s.%(ext)s'),
            'quiet': True,
            'merge_output_format': 'mp4' if not config['is_audio'] else None,
        }

        if config['is_audio']:
            dl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': config['proc'],
                'preferredquality': config.get('br', '192'),
            }]

        self.start_btn.configure(state="disabled")
        threading.Thread(target=self.download_logic, args=(link, dl_opts), daemon=True).start()

if __name__ == "__main__":
    app_root = ctk.CTk()
    YouTubeDownloader(app_root)
    app_root.mainloop()