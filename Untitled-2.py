import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

class NotepadApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Notepad")
        self.root.geometry("700x500")

        # Variabel untuk file path
        self.file_path = None
        self.is_dark_mode = False

        # Area teks
        self.text_area = tk.Text(root, wrap="word", undo=True, font=("Consolas", 12))
        self.text_area.pack(expand=1, fill="both")

        # Scrollbar
        scrollbar = tk.Scrollbar(self.text_area)
        scrollbar.pack(side="right", fill="y")
        self.text_area.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.text_area.yview)

        # Menu bar
        menu_bar = tk.Menu(root)
        root.config(menu=menu_bar)

        # Menu File
        file_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New", command=self.new_file)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_command(label="Save As", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=root.quit)

        # Menu Edit
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Cut", command=lambda: self.text_area.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: self.text_area.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: self.text_area.event_generate("<<Paste>>"))
        edit_menu.add_separator()
        edit_menu.add_command(label="Undo", command=lambda: self.text_area.event_generate("<<Undo>>"))
        edit_menu.add_command(label="Redo", command=lambda: self.text_area.event_generate("<<Redo>>"))

        # Menu Tools
        tools_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Find", command=self.find_text)
        tools_menu.add_command(label="Toggle Dark/Light Theme", command=self.toggle_theme)
        
        # Shortcut keyboard
        root.bind("<Control-n>", lambda event: self.new_file())
        root.bind("<Control-s>", lambda event: self.save_file())

    # ------------------- File -------------------
    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.file_path = None
        self.root.title("Notepad Advanced - New File")

    def open_file(self):
        file_path = filedialog.askopenfilename(defaultextension=".txt",
                                               filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
        if file_path:
            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    self.text_area.delete(1.0, tk.END)
                    self.text_area.insert(tk.END, file.read())
                self.file_path = file_path
                self.root.title(f"Notepad Advanced - {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal membuka file: {e}")

    def save_file(self):
        if self.file_path:
            try:
                with open(self.file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                messagebox.showinfo("Sukses", "File berhasil disimpan!")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan file: {e}")
        else:
            self.save_as()

    def save_as(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Documents", "*.txt"), ("All Files", "*.*")])
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                self.file_path = file_path
                self.root.title(f"Notepad Advanced - {file_path}")
                messagebox.showinfo("Sukses", "File berhasil disimpan!")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal menyimpan file: {e}")

    # ------------------- Tools -------------------
    def find_text(self):
        word = simpledialog.askstring("Find", "Masukkan teks yang dicari:")
        if word:
            self.text_area.tag_remove("highlight", "1.0", tk.END)
            start_pos = "1.0"
            while True:
                start_pos = self.text_area.search(word, start_pos, stopindex=tk.END)
                if not start_pos:
                    break
                end_pos = f"{start_pos}+{len(word)}c"
                self.text_area.tag_add("highlight", start_pos, end_pos)
                self.text_area.tag_config("highlight", background="yellow", foreground="black")
                start_pos = end_pos

    def toggle_theme(self):
        if not self.is_dark_mode:
            self.text_area.config(bg="black", fg="white", insertbackground="white")
            self.is_dark_mode = True
        else:
            self.text_area.config(bg="white", fg="black", insertbackground="black")
            self.is_dark_mode = False

# ------------------- Main -------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = NotepadApp(root)
    root.mainloop()
