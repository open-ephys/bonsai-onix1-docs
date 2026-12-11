from load_arrow import load_arrow_file

table = load_arrow_file("memory-monitor_0.arrow", start=10, end=50, columns=['Clock', 'PercentUsed'])