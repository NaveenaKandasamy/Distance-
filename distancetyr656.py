import numpy as np
import matplotlib.pyplot as plt

# List of file paths for XVG files
file_paths = ['distance500Cside.xvg', 'distance500Havside.xvg', 'distanceD500side.xvg']

# Define colors for each file
colors = ['blue', 'orange', 'green']

# Define custom labels for each file
custom_labels = ['cognate', 'homogentisic accid', 'DHBA']

# Plotting
plt.figure(figsize=(4, 3))  # Adjust size as needed

for file_path, color, label in zip(file_paths, colors, custom_labels):
    data = np.loadtxt(file_path, skiprows=1)
    time = data[:, 0]
    distance = data[:, 1]  # Assuming the distance is in the second column
    
    # Plot distance against time with custom label
    plt.plot(time, distance, label=label, color=color)

plt.xlabel('Time (ns)')
plt.ylabel('Distance (nm) Tyr656')

plt.legend()
plt.grid(False)
plt.xlim(0, 500)  # Set x-axis limit from 0 to 500 ns

plt.tight_layout()
plt.show()

