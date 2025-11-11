import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import matplotlib.pyplot as plt



def show_pie_chart(summary_dict):
    if not summary_dict:
        messagebox.showinfo("Info", "No categorized files to display.")
        return

    msg = "\n".join([f"{k}: {v} files" for k, v in summary_dict.items()])
    messagebox.showinfo("File Count Summary", msg)

    categories = list(summary_dict.keys())`
    counts = list(summary_dict.values())
    total_files = sum(counts)

    plt.figure(figsize=(6, 6))
    colors = ['#5DADE2', '#48C9B0', '#F4D03F', '#E67E22', '#AF7AC5', '#EC7063', '#85929E']
    plt.pie(
        counts,
        labels=categories,
        autopct=lambda pct: f"{pct:.1f}%\n({int(pct * total_files / 100)} files)",
        startangle=140,
        colors=colors
    )
    plt.title(f"File Distribution by Category (Total: {total_files} files)")
    plt.show()


def organize_files(source_folder):
    file_types = {
        'Documents': ['.pdf', '.docx', '.txt', '.pptx', '.xlsx'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
        'Music': ['.mp3', '.wav', '.flac'],
        'Compressed': ['.zip', '.rar', '.7z', '.tar'],
        'Programs': ['.exe', '.msi', '.bat', '.sh'],
        'Code Files': ['.py', '.java', '.cpp', '.html', '.css', '.js']
    }

    if not os.path.exists(source_folder):
        messagebox.showerror("Error", "Selected folder does not exist.")
        return

    for file in os.listdir(source_folder):
        file_path = os.path.join(source_folder, file)

        if os.path.isfile(file_path):
            ext = os.path.splitext(file)[1].lower()
            moved = False

            for folder, extensions in file_types.items():
                if ext in extensions:
                    dest_folder = os.path.join(source_folder, folder)
                    os.makedirs(dest_folder, exist_ok=True)
                    shutil.move(file_path, os.path.join(dest_folder, file))
                    moved = True
                    break

            if not moved:
                other_folder = os.path.join(source_folder, 'Others')
                os.makedirs(other_folder, exist_ok=True)
                shutil.move(file_path, os.path.join(other_folder, file))

    summary = {}
    for folder in file_types.keys():
        folder_path = os.path.join(source_folder, folder)
        if os.path.exists(folder_path):
            summary[folder] = len(os.listdir(folder_path))
    other_folder_path = os.path.join(source_folder, 'Others')
    if os.path.exists(other_folder_path):
        summary['Others'] = len(os.listdir(other_folder_path))

    messagebox.showinfo("Success", "Files organized successfully!")
    show_pie_chart(summary)


# -------------------- CLEAN EMPTY FOLDERS --------------------
def clean_empty_folders(source_folder):
    removed = 0
    for root, dirs, _ in os.walk(source_folder, topdown=False):
        for d in dirs:
            folder_path = os.path.join(root, d)
            if not os.listdir(folder_path):
                os.rmdir(folder_path)
                removed += 1
    messagebox.showinfo("Clean Folders", f"Removed {removed} empty folders.")


# -------------------- RENAME FOLDER --------------------
def rename_folder():
    folder = filedialog.askdirectory(title="Select Folder to Rename")
    if not folder:
        return
    new_name = simpledialog.askstring("Rename Folder", "Enter new folder name:")
    if not new_name:
        return
    parent_dir = os.path.dirname(folder)
    new_path = os.path.join(parent_dir, new_name)
    try:
        os.rename(folder, new_path)
        messagebox.showinfo("Success", f"Folder renamed to '{new_name}' successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to rename folder:\n{e}")


# -------------------- FOLDER SELECTION --------------------
def select_folder(action):
    folder = filedialog.askdirectory(title="Select Folder")
    if folder:
        action(folder)


# -------------------- GUI SETUP --------------------
root = tk.Tk()
root.title("Digital Asset Deconvolution System")
root.geometry("520x460")
root.config(bg="#eaf2f8")

tk.Label(
    root,
    text="Digital Asset Deconvolution System",
    font=("Arial", 14, "bold"),
    bg="#eaf2f8",
    fg="#2e4053"
).pack(pady=20)

tk.Label(
    root,
    text="Organize, Clean & Visualize your Files.",
    font=("Arial", 11),
    bg="#eaf2f8"
).pack(pady=5)

tk.Button(
    root,
    text="Organize Files",
    command=lambda: select_folder(organize_files),
    bg="#1abc9c",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=8
).pack(pady=10)

tk.Button(
    root,
    text="Clean Empty Folders",
    command=lambda: select_folder(clean_empty_folders),
    bg="#e67e22",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=8
).pack(pady=10)

tk.Button(
    root,
    text="Rename Folder",
    command=rename_folder,
    bg="#9b59b6",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=20,
    pady=8
).pack(pady=10)

tk.Label(
    root,
    text="Developed by Alok & Sudipta",
    font=("Arial", 9, "italic"),
    bg="#eaf2f8",
    fg="#566573"
).pack(side="bottom", pady=10)

root.mainloop()
