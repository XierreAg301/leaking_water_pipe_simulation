import numpy as np

pipe_length_m = 20.0
node_count = 5
positions_m = np.linspace(0.0, pipe_length_m, node_count)

sample_times_s = np.arange(0, 9, 2)

time_count = len(sample_times_s)
position_count = len(positions_m)
ppm_grid = np.zeros((time_count, position_count))

initial_ppm = np.array([80.0, 0.0, 0.0, 0.0, 0.0])
ppm_grid[0, :] = initial_ppm

diffusion_rate = 0.20

for time_idx in range(1, time_count):
    ppm_grid[time_idx, :] = ppm_grid[time_idx - 1, :]

    for pos_idx in range(1, position_count - 1):
        ppm_change = diffusion_rate * (
            ppm_grid[time_idx - 1, pos_idx - 1]
            - 2 * ppm_grid[time_idx - 1, pos_idx]
            + ppm_grid[time_idx - 1, pos_idx + 1]
        )
        ppm_grid[time_idx, pos_idx] += ppm_change

print("Positions (m):", positions_m)
print("Sample times (s):", sample_times_s)
print("Pollutant concentration (ppm):")
print(ppm_grid)
