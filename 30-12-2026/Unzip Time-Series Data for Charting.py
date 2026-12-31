metrics = [("10:00", 45), ("10:05", 62), ("10:10", 58)]

timestamps = []
cpu = []

for timestamp, cpu_percent in metrics:
    timestamps.append(timestamp)
    cpu.append(cpu_percent)
print("Timestamps:",timestamps, "Cpu Usage :", cpu)
