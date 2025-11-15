import cmd 
import os
import sys
import colorama
from ai import generate_response
import time

colorama.init(autoreset=True)
RED = colorama.Fore.RED
GREEN = colorama.Fore.GREEN
BLUE = colorama.Fore.BLUE
RESET = colorama.Style.RESET_ALL


class MyShell(cmd.Cmd):
    
    intro = f'''{BLUE} +
         ╭━━━╮╱╱╱╱╱╱╭╮
         ┃╭━╮┃╱╱╱╱╱╱┃┃
         ┃┃╱┃┣╮╭┳┳━━┫┃╭┳━━┳━╮
         ┃┃╱┃┃┃┃┣┫╭━┫╰╯┫┃━┫╭╯
         ┃╰━╯┃╰╯┃┃╰━┫╭╮┫┃━┫┃
         ╰━━╮┣━━┻┻━━┻╯╰┻━━┻╯
         ╱╱╱╰╯\n
Type 'help' to see available commands.'''
    
    prompt = GREEN + '(admin) '

    #color change
    def do_color(self, arg):
        """Change the prompt color.Usage : pcolor <color>"""
        pcolors = {
            'red': RED,
            'green': GREEN,
            'blue': BLUE,
            'reset': RESET
        }
        color = arg.strip().lower()
        if color in pcolors:
            self.prompt = pcolors[color] + '(admin) '
            print(f"Prompt color changed to {color}.")
        else:
            print("Available colors: red, green, blue, reset")
    #basic exit command
    def do_exit(self, arg):
        """Exit the shell."""
        print("Goodbye!")
        return True
    #basic listing and changing directories
    def do_ls(self, path):
        """List files in the given directory."""
        directory = path if path else '.'
        try:
            files = os.listdir(directory)
            for f in files:
                print(f)
        except FileNotFoundError:
            print(f"No such directory: {directory}")

    def do_cd(self, path):
        """Change the current working directory."""
        try:
            os.chdir(path)
            print(f"Changed directory to {os.getcwd()}")
            if not path:
                print("Current Directory:", os.getcwd())
        except FileNotFoundError:
            print(f"No such directory: {path}")
    #open ai chat in new terminal window
    def do_aichat(self, arg):
        """Open a new terminal window and start a AI chat there."""
        # Determine absolute path to ai.py and python executable
        ai_script = os.path.join(os.path.dirname(__file__), 'ai.py')
        python_exe = sys.executable or 'python'

        # Use start cmd /k so the window stays open after the script exits
        cmdline = f'start cmd /k "{python_exe} \"{ai_script}\" {arg}"'
        try:
            os.system(cmdline)
        except Exception as e:
            print(f"Failed to open AI chat window: {e}")
    #open new terminal window
    def do_window(self, arg):
        """Open a new terminal window."""

        Loading = [
            "Loading...",
            "Loading..",
            "Loading.",
            "Loading",
            ]
        
        for L in Loading:
                print(L, end='\r')
        time.sleep(2)    
        if os.name == 'nt':  # Windows
            ai_script = os.path.join(os.path.dirname(__file__), 'ai.py')
            python_exe = sys.executable or 'python'
            os.system(f'start cmd /k "{python_exe} \"{ai_script}\""')
            
        else:  # macOS and Linux
            os.system('shell.py')

if __name__ == '__main__':
    MyShell().cmdloop()
    

