import platform
import psutil
import socket

def get_os_info():
    """Gathers basic OS and hardware information."""
    info = {
        "Operating System": platform.system(),
        "OS Version": platform.release(),
        "System Architecture": platform.machine(),
        "Processor": platform.processor(),
        "CPU Cores": str(psutil.cpu_count(logical=True)),
        "Total RAM": f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB"
    }
    return info

def get_network_info():
    """Gathers basic network information."""
    hostname = socket.gethostname()
    try:

        ip_address = socket.gethostbyname(hostname)
    except:
        ip_address = "Unknown"
        

    interfaces = list(psutil.net_if_addrs().keys())
    
    info = {
        "Hostname": hostname,
        "Local IP Address": ip_address,
        "Active Adapters": ", ".join(interfaces[:3]) # Shows up to 3 adapters
    }
    return info
def get_running_processes():
    """Gathers the top 5 memory-consuming processes."""
    processes = []
    # Look through every running process
    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            if proc.info['memory_percent'] is not None:
                processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            # Skip any system processes that Windows won't let us read
            pass

    # Sort the list to find the ones using the most memory
    processes = sorted(processes, key=lambda p: p['memory_percent'], reverse=True)
    
    # Format the top 5 for our table
    top_5 = {}
    for i, p in enumerate(processes[:5]):
        top_5[f"Process {i+1} ({p['name']})"] = f"PID: {p['pid']} | RAM Usage: {round(p['memory_percent'], 2)}%"
        
    return top_5