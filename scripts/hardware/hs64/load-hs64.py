# Import necessary packages
import numpy as np
from datetime import datetime, timezone
import pyarrow as pa
import matplotlib.pyplot as plt
from pathlib import Path

#%% Set parameters for loading data

suffix = 0                    # Change to match filenames' suffix
data_directory = Path('./')   # Change to match files' directory
plot_num_channels = 10        # Number of channels to plot
start_t = 0                   # Plot start time (seconds)
end_t = np.inf                # Plot end time (seconds) "np.inf" ends the plot at the last sample in the recording

# RHD2164 constants
gain_to_uV_ephys = 0.195
offset_ephys = 32768
gain_to_V_aux = 37.4e-6
num_channels_aux = 3

def load_arrow(file_name):
    """Memory-map an Arrow file written by DataFrameWriter. Data is read from disk only when it is used."""
    return pa.ipc.open_file(pa.memory_map(str(data_directory / file_name))).read_all()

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
meta = np.genfromtxt(data_directory / f'start-time_{suffix}.csv', delimiter=',', dtype=dt, skip_header=1,
                     converters={0: to_utc})
print(f'Recording was started at {meta["time"]} GMT')
print(f'Acquisition clock rate was {meta["acq_clk_hz"] / 1e6 } MHz')

#%% Load RHD2164 data

rhd2164 = time_slice(load_arrow(f'rhd2164_{suffix}.arrow'), start_t, end_t)

# Convert clock cycles to seconds
rhd2164_time = rhd2164['Clock'].to_numpy() / meta['acq_clk_hz']

# Scale ephys data to µV and aux data to V
ephys = np.asarray(rhd2164.select([f'AmplifierData{i}' for i in range(plot_num_channels)]))
ephys_uV = (ephys.astype(np.float32) - offset_ephys) * gain_to_uV_ephys
aux = np.asarray(rhd2164.select([f'AuxData{i}' for i in range(num_channels_aux)]))
aux_V = aux.astype(np.float32) * gain_to_V_aux

#%% Load BNO055 data

bno055_table = time_slice(load_arrow(f'bno055_{suffix}.arrow'), start_t, end_t)
bno055 = {
    'euler': np.asarray(bno055_table.select(['EulerAngle_Yaw', 'EulerAngle_Pitch', 'EulerAngle_Roll'])),
    'quat': np.asarray(bno055_table.select(['Quaternion_X', 'Quaternion_Y', 'Quaternion_Z', 'Quaternion_W'])),
    'accel': np.asarray(bno055_table.select(['Acceleration_X', 'Acceleration_Y', 'Acceleration_Z'])),
    'grav': np.asarray(bno055_table.select(['Gravity_X', 'Gravity_Y', 'Gravity_Z'])),
}

# Convert clock cycles to seconds
bno055_time = bno055_table['Clock'].to_numpy() / meta['acq_clk_hz']

#%% Load TS4231 data

ts4231_table = time_slice(load_arrow(f'ts4231v1-calibrated_{suffix}.arrow'), start_t, end_t)
ts4231_position = np.asarray(ts4231_table.select(['Position_X', 'Position_Y', 'Position_Z']))

# Convert clock cycles to seconds
ts4231_time = ts4231_table['Clock'].to_numpy() / meta['acq_clk_hz']

#%% Plot RHD2164 ephys data

fig, ax = plt.subplots(1, 1)

col_indices = np.arange(plot_num_channels)[np.newaxis, :]
offset_uV = ephys_uV + 1000 * col_indices
ax.plot(rhd2164_time, offset_uV)
ax.set_xlabel('Time (seconds)')
ax.set_ylabel('Channel Number')
ax.set_yticks(1000 * np.arange(plot_num_channels))
ax.set_yticklabels(np.arange(plot_num_channels))
ax.set_title('RHD2164 Ephys Data')

scale_bar_length = 1000  # µV
scale_bar_x = ax.get_xlim()[0]
scale_bar_y = ax.get_ylim()[0]

ax.text(scale_bar_x, scale_bar_y,
        f'  {scale_bar_length} µV',
        va='bottom', ha='left', fontsize=10,
        bbox=dict(boxstyle='round,pad=0.5', facecolor='white', alpha=0.7, edgecolor='none'))
ax.plot([scale_bar_x, scale_bar_x],
        [scale_bar_y, scale_bar_y + scale_bar_length],
        'k-', linewidth=2, zorder=10)

fig.set_size_inches((8,8))
fig.tight_layout()

#%% Plot BNO055, TS4231V1, and RHD2164 aux data

fig, axes = plt.subplots(6, 1, sharex=True)

# Plot RHD2164 aux data
axes[0].plot(rhd2164_time, aux_V)
axes[0].set_ylabel('Voltage (V)')
axes[0].set_title('RHD2164 Aux Data')

# Plot BNO055 data
axes[1].plot(bno055_time, bno055['euler'])
axes[1].set_ylabel('degrees')
axes[1].set_title('Euler Angles')
axes[1].legend(['Yaw', 'Pitch', 'Roll'],loc='lower right')

axes[2].plot(bno055_time, bno055['quat'])
axes[2].set_title('Quaternion')
axes[2].legend(['X', 'Y', 'Z', 'W'],loc='lower right')

axes[3].plot(bno055_time, bno055['accel'])
axes[3].set_ylabel('m/s²')
axes[3].set_title('Linear Acceleration')
axes[3].legend(['X', 'Y', 'Z'],loc='lower right')

axes[4].plot(bno055_time, bno055['grav'])
axes[4].set_ylabel('m/s²')
axes[4].set_title('Gravity Vector')
axes[4].legend(['X', 'Y', 'Z'],loc='lower right')

# Plot TS4231 data
axes[5].plot(ts4231_time, ts4231_position)
axes[5].set_xlabel('Time (s)')
axes[5].set_ylabel('Position (units)')
axes[5].set_title('Position Data')
axes[5].legend(['X', 'Y', 'Z'],loc='lower right')

fig.set_size_inches((8,8))
fig.tight_layout()

#%% Show all plots

plt.show()
