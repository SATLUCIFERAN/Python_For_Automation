
import psutil
import datetime
import platform

# The maximum acceptable CPU load before the bot should pause its work

CPU_ALERT_THRESHOLD = 85.0

def check_system_pulse():    
    print("--- Starting System Watchdog Ritual ---")
    print(f"System: {platform.system()} {platform.release()}")
    print(f"Boot Time: {datetime.datetime.\
                        fromtimestamp(psutil.boot_time()).\
                                      strftime('%Y-%m-%d %H:%M:%S')}")

    # 1. CPU Metrics
    # psutil.cpu_percent() calculates the average CPU usage over the last X seconds (default is 0.1)
    cpu_usage = psutil.cpu_percent(interval=1) 
    cpu_cores = psutil.cpu_count(logical=False)
    cpu_threads = psutil.cpu_count(logical=True)
    
    print("\n[ CPU STATUS ]")
    print(f"Cores (Physical): {cpu_cores}")
    print(f"Threads (Logical): {cpu_threads}")
    print(f"Usage: {cpu_usage:.1f}%")

    # 2. Memory Metrics
    memory = psutil.virtual_memory()
    mem_total_gb = memory.total / (1024 ** 3)
    mem_used_gb = memory.used / (1024 ** 3)
    mem_free_gb = memory.available / (1024 ** 3)
    
    print("\n[ MEMORY STATUS ]")
    print(f"Total: {mem_total_gb:.2f} GB")
    print(f"Used: {mem_used_gb:.2f} GB ({memory.percent:.1f}%)")
    print(f"Free/Available: {mem_free_gb:.2f} GB")

    # 3. Defensive Programming: Load Check
    if cpu_usage > CPU_ALERT_THRESHOLD:
        print(f"\n WARNING: High CPU Load Detected ({cpu_usage:.1f}%)." 
               "Automation should pause.")
    else:
        print("\n System running normally. Ready for automation.")

# Execute the core function
if __name__ == "__main__":
    check_system_pulse()
