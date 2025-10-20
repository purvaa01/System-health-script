import os
import platform
import subprocess
from datetime import datetime

def run_command(cmd):
    """Safely run a shell command and return its output."""
    try:
        result = subprocess.getoutput(cmd)
        return result.strip()
    except Exception as e:
        return f"Error: {e}"

def get_system_info():
    system_name = platform.system()
    release = platform.release()
    version = platform.version()
    return f"{system_name} {release} ({version})"

def get_uptime():
    return run_command("uptime -p || uptime")

def get_disk_usage():
    return run_command("df -h --total | grep total")

def get_memory_usage():
    return run_command("free -m | awk 'NR==2{printf \"%s/%sMB (%.2f%%)\", $3,$2,$3*100/$2 }'")

def get_cpu_load():
    return run_command("top -bn1 | grep 'Cpu(s)' | awk '{print $2 + $4}'")

def log_results(data):
    log_file = "system_log.txt"
    with open(log_file, "a") as f:
        f.write(data + "\n")

def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    info = f"""
=========================
System Health Report
Time: {now}
=========================
System: {get_system_info()}
Uptime: {get_uptime()}
Disk Usage: {get_disk_usage()}
Memory Usage: {get_memory_usage()}
CPU Load: {get_cpu_load()}%
"""
    print(info)
    log_results(info)

if __name__ == "__main__":
    main()

