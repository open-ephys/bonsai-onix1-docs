# Import necessary packages
import os
import numpy as np
from datetime import datetime, timezone
import pyarrow as pa
import matplotlib.pyplot as plt

#%% Set parameters for loading data

suffix = 0                                                    # Change to match filenames' suffix
data_directory = 'C:/Users/open-ephys/Documents/data/rhs2116' # Change to match files' directory
plot_num_channels = 10                                        # Number of channels to plot
start_t = 3.0                                                 # Plot start time (seconds)
dur = 2.0                                                     # Plot time duration (seconds)

# RHS2116 constants
ac_uV_multiplier = 0.195
ac_offset = 32768
dc_mV_multiplier = -19.23
dc_offset = 512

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
print(f"Recording was started at {meta['time']} GMT")
print(f'Acquisition clock rate was {meta["acq_clk_hz"] / 1e6 } MHz')

#%% Load RHS2116 data

table = time_slice(load_arrow(f'rhs2116pair_{suffix}.arrow'), start_t, start_t + dur)
rhs2116 = {}

# Convert clock cycles to seconds
rhs2116['time'] = table['Clock'].to_numpy() / meta['acq_clk_hz']

# Load and scale RHS2116 AC data
ac = np.asarray(table.select([f'AmplifierData{i}' for i in range(plot_num_channels)]))
rhs2116['ac_uV'] = (ac.astype(np.float32) - ac_offset) * ac_uV_multiplier

# Load and scale RHS2116 DC data
dc = np.asarray(table.select([f'DCData{i}' for i in range(plot_num_channels)]))
rhs2116['dc_mV'] = (dc.astype(np.float32) - dc_offset) * dc_mV_multiplier

#%% Plot time series

fig, axes = plt.subplots(2, 1, sharex=True, figsize=(12, 6))

# Plot RHS2116 AC data
axes[0].plot(rhs2116['time'], rhs2116['ac_uV'])
axes[0].set_ylabel('Voltage (µV)')
axes[0].set_title('RHS2116 AC Data')

# Plot RHS2116 DC data
axes[1].plot(rhs2116['time'], rhs2116['dc_mV'])
axes[1].set_xlabel('Time (s)')
axes[1].set_ylabel('Voltage (mV)')
axes[1].set_title('RHS2116 DC Data')

fig.tight_layout()

plt.show()
