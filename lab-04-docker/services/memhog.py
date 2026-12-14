import time

print("Allocating 64MB buffer...", flush=True)
buf = bytearray(64 * 1024 * 1024)
for i in range(0, len(buf), 4096):
    buf[i] = 1

print("Memory allocated successfully!", flush=True)
while True:
    time.sleep(30)
