# src/gui.py

import tkinter as tk
from tkinter import messagebox
from system_info import get_device_details

def update_system_info():
    system_info = get_device_details()
    text_output.delete(1.0, tk.END)  # Clear the existing text

    for key, value in system_info.items():
        text_output.insert(tk.END, f"{key}: {value}\n")

# Initialize the main window
root = tk.Tk()
root.title("Device Information")

# Create a button to refresh the system info
refresh_button = tk.Button(root, text="Refresh System Info", command=update_system_info)
refresh_button.pack(pady=20)

# Create a Text widget to display the system info
text_output = tk.Text(root, height=15, width=80)
text_output.pack(pady=20)

# Enable text wrapping to break long lines
text_output.config(wrap=tk.WORD)  # Wrap at word boundaries

# Add padding to the text widget (left and right)
text_output.config(padx=6)  # Padding on left and right of the text

# Call the update_system_info function immediately to show info on start
update_system_info()  # This will update the Text widget with system info when the app opens

# Start the Tkinter event loop
root.mainloop()
