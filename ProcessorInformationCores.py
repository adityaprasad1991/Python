import psutil
import platform

print("Processor :", platform.processor)
print("Architectuer :", platform.machine)
print("Physical cores: ", psutil.cpu_count(logical=False))
print("Logical cores: ", psutil.cpu_count(logical=True))