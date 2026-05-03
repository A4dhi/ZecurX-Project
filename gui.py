import tkinter as tk
from tkinter import messagebox, scrolledtext
import enumerator

def run_scan():
    # Clear previous results
    result_area.delete(1.0, tk.END)
    
    # Gather Data using your enumerator module
    os_info = enumerator.get_os_info()
    net_info = enumerator.get_network_info()
    users = enumerator.get_user_accounts()
    
    # Format display text
    report = "--- ZecurX System Scan ---\n"
    for k, v in os_info.items(): report += f"{k}: {v}\n"
    report += f"\nHostname: {net_info['Hostname']}\n"
    report += f"Local IP: {net_info['Local IP']}\n"
    report += "\nActive Users:\n"
    for k, v in users.items(): report += f"- {v}\n"
    
    # Insert into text area
    result_area.insert(tk.INSERT, report)
    messagebox.showinfo("Success", "System Scan Completed Successfully!")

# Setup Window
root = tk.Tk()
root.title("ZecurX AI Enumerator - GUI")
root.geometry("500x400")

# UI Elements
label = tk.Label(root, text="ZecurX Security Analysis Tool", font=("Arial", 14, "bold"))
label.pack(pady=10)

btn = tk.Button(root, text="Run Full System Scan", command=run_scan, bg="#d32f2f", fg="white", font=("Arial", 10, "bold"))
btn.pack(pady=10)

result_area = scrolledtext.ScrolledText(root, width=55, height=15)
result_area.pack(pady=10)

root.mainloop()