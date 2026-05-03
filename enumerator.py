import platform
import psutil
import socket
import os

def get_os_info():
    """Requirement: Operating system information and version"""
    return {
        "OS": platform.system(),
        "OS Release": platform.release(),
        "Architecture": platform.machine(),
        "Processor": platform.processor(),
        "Total RAM (GB)": round(psutil.virtual_memory().total / (1024**3), 2)
    }

def get_network_info():
    """Requirement: Network connections and configurations"""
    hostname = socket.gethostname()
    return {
        "Hostname": hostname, 
        "Local IP": socket.gethostbyname(hostname)
    }

def get_running_processes():
    """Requirement: Running processes and services"""
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    
    # Sort by memory usage and get top 5
    processes = sorted(processes, key=lambda p: p['memory_percent'] or 0, reverse=True)[:5]
    return {p['name']: f"PID: {p['pid']}, Mem: {round(p['memory_percent'] or 0, 2)}%" for p in processes}

def get_user_accounts():
    """Requirement: User accounts and groups"""
    users = psutil.users()
    if not users:
        return {"Users": "No active GUI users found."}
    return {f"User {i+1}": u.name for i, u in enumerate(users)}

def get_environment_variables():
    """Requirement: Environment variables"""
    safe_vars = {}
    # Gathers a subset of standard environment variables
    for key in ['PATH', 'USER', 'USERNAME', 'SHELL', 'OS']:
        if key in os.environ:
            val = os.environ[key]
            # Truncate long paths for readability
            safe_vars[key] = val[:50] + "..." if len(val) > 50 else val
    return safe_vars