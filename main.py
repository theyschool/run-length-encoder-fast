import os
import re

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read().strip()
# XOR against itself shifted by one byte: a result byte is nonzero
# exactly where a new run starts (the first byte is nonzero too).
n = int.from_bytes(data, "big")
diff = (n ^ (n >> 8)).to_bytes(len(data), "big")
starts = [m.start() for m in re.finditer(rb"[^\x00]", diff)]
counts = [str(i).encode() for i in range(10000)]
letters = [bytes([c]) for c in range(256)]
parts = []
prev = 0
for end in starts[1:] + [len(data)]:
    run = end - prev
    parts.append(letters[data[prev]] + (counts[run] if run < 10000 else str(run).encode()))
    prev = end
os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-2] + "out", "wb") as f:
    f.write(b"".join(parts) + b"\n")
