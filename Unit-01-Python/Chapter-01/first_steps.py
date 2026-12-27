"""No packages needed. Try changing the samples and predicting the result."""
from statistics import mean

latencies_ms = [18, 24, 21, 97]
slow = [ms for ms in latencies_ms if ms > 50]
print("samples:", len(latencies_ms))
print("mean (ms):", mean(latencies_ms))
print("over 50 ms:", slow)
