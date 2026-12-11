import platform
import psutil

print("=" * 50)
print("LOCAL LINUX HARDWARE ASSISTANT")
print("=" * 50)

print("\nSYSTEM INFORMATION")

print(f"System      : {platform.system()}")
print(f"Release     : {platform.release()}")
print(f"Machine     : {platform.machine()}")
print(f"Processor   : {platform.processor()}")

memory = psutil.virtual_memory()

print("\nMEMORY DETAILS")

print(f"Total RAM   : {memory.total / (1024**3):.2f} GB")
print(f"Available   : {memory.available / (1024**3):.2f} GB")
print(f"Used        : {memory.used / (1024**3):.2f} GB")
print(f"Usage       : {memory.percent}%")

disk = psutil.disk_usage('/')

print("\nDISK DETAILS")

print(f"Total Disk  : {disk.total / (1024**3):.2f} GB")
print(f"Used Disk   : {disk.used / (1024**3):.2f} GB")
print(f"Free Disk   : {disk.free / (1024**3):.2f} GB")

print("\nAssistant Response")

print("""
You can use this information to answer:

1. How much RAM do I have?
2. How much storage is available?
3. What processor is installed?
4. Basic Linux hardware information.
""")