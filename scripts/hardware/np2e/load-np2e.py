# Import necessary packages
import os
import numpy as np
import pyarrow as pa
import matplotlib.pyplot as plt
import probeinterface
import probeinterface.plotting

#%% Set parameters for loading data

suffix = 0                                                 # Change to match filenames' suffix
data_directory = 'C:/Users/open-ephys/Documents/data/np2e' # Change to match files' directory
plot_num_channels = 10                                     # Number of channels to plot
start_t = 3.0                                              # Plot start time (seconds)
dur = 2.0                                                  # Plot time duration (seconds)

# Neuropixels 2.0 constants
gain_to_uV = 3.05176
sample_offset = 2048

def load_arrow(file_name):
    """Memory-map an Arrow file written by DataFrameWriter. Data is read from disk only when it is used."""
    return pa.ipc.open_file(pa.memory_map(os.path.join(data_directory, file_name))).read_all()

def time_slice(table, start_t, end_t):
    """Keep the rows of a table whose Clock is from start_t up to end_t seconds."""
    time = table['Clock'].to_numpy() / meta['acq_clk_hz']
    first, last = np.searchsorted(time, [start_t, end_t])
    return table.slice(first, last - first)

def load_probe(file_name):
    """Load the time (in seconds) and the scaled amplifier data (in µV) of a Neuropixels 2.0 probe."""
    table = time_slice(load_arrow(file_name), start_t, start_t + dur)
    time = table['Clock'].to_numpy() / meta['acq_clk_hz']
    data = np.asarray(table.select([f'AmplifierData{i}' for i in range(plot_num_channels)]))
    data_uV = (data.astype(np.float32) - sample_offset) * gain_to_uV
    return time, data_uV

#%%  Load acquisition session data

dt = {'names': ('time', 'acq_clk_hz', 'block_read_sz', 'block_write_sz'),
      'formats': ('datetime64[us]', 'u4', 'u4', 'u4')}
meta = np.genfromtxt(os.path.join(data_directory, f'start-time_{suffix}.csv'), delimiter=',', dtype=dt, skip_header=1)
print(f'Recording was started at {meta["time"]} GMT')
print(f'Acquisition clock rate was {meta["acq_clk_hz"] / 1e6 } MHz')

#%% Load Neuropixels 2.0 Probe A data

time_a, uV_a = load_probe(f'np2-a_{suffix}.arrow')

#%% Load Neuropixels 2.0 Probe B data

# time_b, uV_b = load_probe(f'np2-b_{suffix}.arrow')

#%% Load BNO055 data

bno055_table = time_slice(load_arrow(f'bno055_{suffix}.arrow'), start_t, start_t + dur)
bno055 = {
    'euler': np.asarray(bno055_table.select(['EulerAngle_Yaw', 'EulerAngle_Pitch', 'EulerAngle_Roll'])),
    'quat': np.asarray(bno055_table.select(['Quaternion_X', 'Quaternion_Y', 'Quaternion_Z', 'Quaternion_W'])),
    'accel': np.asarray(bno055_table.select(['Acceleration_X', 'Acceleration_Y', 'Acceleration_Z'])),
    'grav': np.asarray(bno055_table.select(['Gravity_X', 'Gravity_Y', 'Gravity_Z'])),
}

# Convert clock cycles to seconds
bno055_time = bno055_table['Clock'].to_numpy() / meta['acq_clk_hz']

#%% Plot time series

fig = plt.figure(figsize=(12, 8))

# Plot scaled Neuropixels 2.0 probe A data
plt.subplot(611)
plt.plot(time_a, uV_a)
plt.xlabel('Time (seconds)')
plt.ylabel('µV')
plt.title('Neuropixels 2.0 Probe A')

# Plot scaled Neuropixels 2.0 probe B data
plt.subplot(612)
# plt.plot(time_b, uV_b)
plt.xlabel('Time (seconds)')
plt.ylabel('µV')
plt.title('Neuropixels 2.0 Probe B')

# Plot BNO055 data
plt.subplot(613)
plt.plot(bno055_time, bno055['euler'])
plt.xlabel('Time (seconds)')
plt.ylabel('degrees')
plt.title('Euler Angles')
plt.legend(['Yaw', 'Pitch', 'Roll'])

plt.subplot(614)
plt.plot(bno055_time, bno055['quat'])
plt.xlabel('Time (seconds)')
plt.title('Quaternion')
plt.legend(['X', 'Y', 'Z', 'W'])

plt.subplot(615)
plt.plot(bno055_time, bno055['accel'])
plt.xlabel('Time (seconds)')
plt.ylabel('m/s\u00b2')
plt.title('Linear Acceleration')
plt.legend(['X', 'Y', 'Z'])

plt.subplot(616)
plt.plot(bno055_time, bno055['grav'])
plt.xlabel('Time (seconds)')
plt.ylabel('m/s\u00b2')
plt.title('Gravity Vector')
plt.legend(['X', 'Y', 'Z'])

fig.tight_layout()

#%% Load and plot Neuropixels 2.0 ProbeInterface probe group

np2_config_a = probeinterface.io.read_probeinterface(os.path.join(data_directory, 'np2-config-a.json'))
# np2_config_b = probeinterface.io.read_probeinterface(os.path.join(data_directory, 'np2-config-b.json'))

fig = plt.figure()

plt.subplot(121)
ax_a = plt.gca()
probeinterface.plotting.plot_probegroup(np2_config_a, show_channel_on_click=True, ax=ax_a)
plt.title('Neuropixels 2.0 Probe A')

plt.subplot(122)
ax_b = plt.gca()
# probeinterface.plotting.plot_probegroup(np2_config_b, show_channel_on_click=True, ax=ax_b)
plt.title('Neuropixels 2.0 Probe B')

plt.show()
