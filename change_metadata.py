import tkinter as tk 
from tkinter import ttk
from tkinter import filedialog
import subprocess
def main():
    app = Application()
    app.mainloop()

class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Change Metadata")
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.file_selector = FileSelector(self)
        self.file_selector.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        frame2 = InputForm(self, "Title")
        frame2.grid(row=1, column=0, padx=5, pady=5)
        frame3 = InputForm(self, "Author")
        frame3.grid(row=2, column=0, padx=5, pady=5)
        
class FileSelector(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=1)
        self.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        self.file_path = None
        self.file_label = ttk.Label(self, text="No file selected")
        self.file_label.grid(row=0, column=0, sticky="nw")
        self.select_btn = ttk.Button(self, text="Select File", command=self.select_file)
        self.select_btn.grid(row=0, column=1,sticky="ne")
        self.file_title = ttk.Label(self, text="Title:")
        self.file_title.grid(row=1, column=0, sticky="w")
        self.file_author = ttk.Label(self, text="Author:")
        self.file_author.grid(row=2, column=0, sticky="w")
        
    def select_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.file_path = file_path
            self.file_label.config(text=file_path)
            self.file_title.config(text="Title: " + subprocess.run(["exiftool", "-s3", "-Title", file_path], capture_output=True, text=True).stdout.strip())
            self.file_author.config(text="Author: " + subprocess.run(["exiftool", "-s3", "-Author", file_path], capture_output=True, text=True).stdout.strip())
    
    def get_file_path(self):
        return self.file_path
            
class InputForm(ttk.Frame):
    def __init__(self,parent,target_metadata):
        super().__init__(parent)
        self.target_metadata = target_metadata
        self.app = parent
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        
        self.entry = ttk.Entry(self)
        self.entry.grid(row=0, column=0, sticky="w")
        self.entry.bind(sequence = "<Return>", func = lambda event: self.change_label())

        self.change_btn =  ttk.Button(self, text=f"Change {self.target_metadata}", command=self.change_label)
        self.change_btn.grid(row=0, column=1, sticky="w")
    
    def change_label(self):
        new_metadata = self.entry.get()
        file_path = None
        if hasattr(self.app, 'file_selector'):
            file_path = self.app.file_selector.get_file_path()

        if not new_metadata:
            print('No metadata provided')
            return

        if not file_path:
            print('No file selected')
            return

        cmd = ["exiftool", f"-{self.target_metadata}={new_metadata}", file_path]
        # print('Running:', ' '.join(cmd))
        subprocess.run(cmd)

        # refresh displayed metadata in the FileSelector
        try:
            title = subprocess.run(["exiftool", "-s3", "-Title", file_path], capture_output=True, text=True).stdout.strip()
            author = subprocess.run(["exiftool", "-s3", "-Author", file_path], capture_output=True, text=True).stdout.strip()
            self.app.file_selector.file_title.config(text="Title: " + title)
            self.app.file_selector.file_author.config(text="Author: " + author)
        except Exception:
            pass

if __name__ == "__main__":
    main()