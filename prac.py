import tkinter as tk
from tkinter import scrolledtext
import os
import socket
import shlex
class MinimalConsole:
    def __init__(self, root):
        self.root = root
        username = os.getlogin()
        hostname = socket.gethostname()
        self.root.title(f"Эмулятор - [{username}@{hostname}]")
        self.root.geometry("800x600")
        self.current_dir = os.getcwd()
        self.output_area = scrolledtext.ScrolledText(root, wrap=tk.WORD,bg="black",fg="white",font=("Consolas", 10),insertbackground="white")
        self.output_area.pack(expand=True, fill=tk.BOTH, padx=5, pady=5)
        self.output_area.config(state=tk.DISABLED)
        input_frame = tk.Frame(root)
        input_frame.pack(fill=tk.X, padx=5, pady=5)
        self.prompt_label = tk.Label(input_frame, text="$ ", font=("Consolas", 10), fg="green")
        self.prompt_label.pack(side=tk.LEFT)
        self.input_entry = tk.Entry(input_frame, font=("Consolas", 10),bg="black",fg="white",insertbackground="white")
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind("<Return>", self.execute_command)
        self.print_output("Подобие консоли\n")
        self.print_output("Доступные команды: ls, cd, exit\n")
        self.print_output("-----------------------------------------\n")
        self.input_entry.focus_set()
    def print_output(self, text):
        self.output_area.config(state=tk.NORMAL)
        self.output_area.insert(tk.END, text)
        self.output_area.see(tk.END)
        self.output_area.config(state=tk.DISABLED)
    def parse_arguments(self, command_line):
        return shlex.split(command_line)
    def execute_command(self, event):
        command_line = self.input_entry.get().strip()
        self.input_entry.delete(0, tk.END)

        if not command_line:
            self.print_output("$ \n")
            return
        self.print_output(f"$ {command_line}\n")

        try:
            args = self.parse_arguments(command_line)
            command = args[0]
            arguments = args[1:]
            if command == "exit":
                self.handle_exit(arguments)
            elif command == "ls":
                self.handle_ls(arguments)
            elif command == "cd":
                self.handle_cd(arguments)
            else:
                raise Exception(f"Неизвестная команда: {command}")
        except Exception as e:
            self.print_output(f"Ошибка: {str(e)}\n")
    def handle_exit(self, arguments):
        self.root.quit()
    def get_string(self, dirr):
        s = ''
        for x in dirr:
            s = s + x + '\n'
        return s
    def handle_ls(self, arguments):
        self.print_output(f"Команда: ls\n")
    def handle_cd(self, arguments):
        self.print_output(f"Команда: cd\n")
        self.print_output(f"Аргументы: {arguments}\n")
def main():
    root = tk.Tk()
    console = MinimalConsole(root)
    root.mainloop()
if __name__ == "__main__":
    main()




