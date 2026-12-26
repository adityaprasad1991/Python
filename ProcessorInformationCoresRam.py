import psutil
import platform

print("Processor :", platform.processor)
print("Architectuer :", platform.machine)
print("Physical cores: ", psutil.cpu_count(logical=False))
print("Logical cores: ", psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("Total RAM :", RAM.total/ (1024**3)," in GB")

HDD = psutil.disk_usage("/")
print("Total HDD :", HDD.total/ (1024**3)," in GB")
print("Used HDD :", HDD.used/ (1024**3)," in GB")
print("Free HDD :", HDD.free/ (1024**3)," in GB")