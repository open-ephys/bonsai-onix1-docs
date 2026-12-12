# Import necessary packages
import os
import numpy as np
from datetime import datetime, timezone
import pyarrow as pa
import pyarrow.compute  # Needed to convert the run-end encoded LfpData columns to NumPy arrays
import matplotlib.pyplot as plt
import probeinterface
import probeinterface.plotting

#%% Set parameters for loading data

suffix = 0                                                 # Change to match filenames' suffix
data_directory = 'C:/Users/open-ephys/Documents/data/np1e' # Change to match files' directory
plot_num_channels = 10                                     # Number of channels to plot
ap_gain = 1000                                             # Change to the ap band gain used
lfp_gain = 50                                              # Change to the lfp band gain used
start_t = 3.0                                              # Plot start time (seconds)
dur = 2.0                                                  # Plot time duration (seconds)

# Neuropixels 1.0 constants
lfp_stride = 12        # One LFP sample is acquired for every 12 AP samples
sample_offset = 512
sample_gain = 1171.875

def load_arrow(file_name):
    """Memory-map an Arrow file written by DataFrameWriter. Data is read from disk only when it is used."""
    return pa.ipc.open_file(pa.memory_map(os.path.join(data_directory, file_name))).read_all()

def time_slice(table, start_t, end_t):
    """Keep the rows of a table whose Clock is from start_t up to end_t seconds."""
    time = table['Clock'].to_numpy() / meta['acq_clk_hz']
    first, last = np.searchsorted(time, [start_t, end_t])
    return table.slice(first, last - first)

#%%  Load acquisition session data

def to_utc(s):
    return np.datetime64(datetime.fromisoformat(s).astimezone(timezone.utc).replace(tzinfo=None), 'us')

dt = {'names': ('time', 'acq_clk_hz', 'block_read_sz', 'block_write_sz'),
      'formats': ('datetime64[us]', 'u4', 'u4', 'u4')}
meta = np.genfromtxt(os.path.join(data_directory, f'start-time_{suffix}.csv'), delimiter=',', dtype=dt, skip_header=1,
                     converters={0: to_utc})
print(f'Recording was started at {meta["time"]} GMT')
print(f'Acquisition clock rate was {meta["acq_clk_hz"] / 1e6 } MHz')

#%% Load Neuropixels 1.0 probe data

np1 = time_slice(load_arrow(f'np1_{suffix}.arrow'), start_t, start_t + dur)

# Convert clock cycles to seconds
ap_time = np1['Clock'].to_numpy() / meta['acq_clk_hz']

# Load and scale Neuropixels 1.0 AP data
ap = np.asarray(np1.select([f'SpikeData{i}' for i in range(plot_num_channels)]))
ap_uV = (ap.astype(np.float32) - sample_offset) * (sample_gain / ap_gain)

# LFP data is sampled at 1/12 of the AP rate, so each LFP sample is repeated over 12 rows.
# Keep one row per LFP sample.
lfp = np.asarray(np1.select([f'LfpData{i}' for i in range(plot_num_channels)]))[::lfp_stride]
lfp_uV = (lfp.astype(np.float32) - sample_offset) * (sample_gain / lfp_gain)
lfp_time = ap_time[::lfp_stride]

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

fig, axes = plt.subplots(6, 1, sharex=True, figsize=(12, 8))

# Plot scaled Neuropixels 1.0 AP data
axes[0].plot(ap_time, ap_uV)
axes[0].set_ylabel('µV')
axes[0].set_title('AP Band Voltage')

# Plot scaled Neuropixels 1.0 LFP data
axes[1].plot(lfp_time, lfp_uV)
axes[1].set_ylabel('µV')
axes[1].set_title('LFP Band Voltage')

# Plot BNO055 data
axes[2].plot(bno055_time, bno055['euler'])
axes[2].set_ylabel('degrees')
axes[2].set_title('Euler Angles')
axes[2].legend(['Yaw', 'Pitch', 'Roll'])

axes[3].plot(bno055_time, bno055['quat'])
axes[3].set_title('Quaternion')
axes[3].legend(['X', 'Y', 'Z', 'W'])

axes[4].plot(bno055_time, bno055['accel'])
axes[4].set_ylabel('m/s\u00b2')
axes[4].set_title('Linear Acceleration')
axes[4].legend(['X', 'Y', 'Z'])

axes[5].plot(bno055_time, bno055['grav'])
axes[5].set_xlabel('Time (s)')
axes[5].set_ylabel('m/s\u00b2')
axes[5].set_title('Gravity Vector')
axes[5].legend(['X', 'Y', 'Z'])

fig.tight_layout()

#%% Load and plot Neuropixels 1.0 probeinterface probe group

np1_config = probeinterface.io.read_probeinterface(os.path.join(data_directory, f'np1-config.json'))
fig, ax = plt.subplots(figsize=(3, 8))
probeinterface.plotting.plot_probegroup(np1_config, show_channel_on_click=True, ax=ax)
fig.tight_layout()

plt.show()
