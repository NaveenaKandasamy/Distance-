import numpy as np
import matplotlib.pyplot as plt

# List of file paths for XVG files
file_paths = ['distance500cav.xvg', 'distance500Havnew.xvg', 'distanceD500av.xvg']



# Plotting
plt.figure(figsize=(8, 6))  # Adjust size as needed

for file_path in file_paths:
    data = np.loadtxt(file_path, skiprows=1)
    time = data[:, 0]
    distance = data[:, 1]  # Assuming the distance is in the second column
    
    # Plot distance against time
    plt.plot(time, distance)

plt.xlabel('Time (ns)')
plt.ylabel('Distance')
plt.title('Distance vs Time')
plt.legend()
plt.grid(True)
plt.xlim(0, 500)  # Set x-axis limit from 0 to 500 ns
plt.tight_layout()
plt.show()

