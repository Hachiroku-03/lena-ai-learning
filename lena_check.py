import numpy as np

repairs_times = np.array([35, 40, 40, 45, 60])

print("Lena starter environment is working...")
print("Repair time", repairs_times)
print("Mean:", np.mean(repairs_times))
print("Varience",  np.var(repairs_times))
print("Standered deviation", np.std(repairs_times))