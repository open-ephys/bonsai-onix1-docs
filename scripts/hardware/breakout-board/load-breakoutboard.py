import numpy as np
from datetime import datetime, timezone
import pyarrow as pa
import matplotlib.pyplot as plt

# Load data from breakout board tutorial workflow
path = '.' # Set to the directory of your data from the example workflow
suffix = '0' # Change to match file names' suffix
plt.close('all')

def load_arrow(file_name):
    """Memory-map an Arrow file written by DataFrameWriter and return it as a PyArrow Table."""
    return pa.ipc.open_file(pa.memory_map(file_name, 'r')).read_all()

#%% Metadata
def to_utc(s):
    return np.datetime64(datetime.fromisoformat(s).astimezone(timezone.utc).replace(tzinfo=None), 'us')

dt = {'names': ('time', 'acq_clk_hz', 'block_read_sz', 'block_write_sz'),
      'formats': ('datetime64[us]', 'u4', 'u4', 'u4')}
meta = np.genfromtxt(path + '/start-time_' + suffix + '.csv', delimiter=',', dtype=dt, skip_header=1,
                     converters={0: to_utc})
print(f"Recording was started at {meta['time']} GMT")

#%% Analog Inputs
analog = load_arrow(path + '/analog-input_' + suffix + '.arrow')
analog_input = {}
analog_input['time'] = analog['Clock'].to_numpy() / meta['acq_clk_hz']
analog_input['data'] = np.asarray(analog.select([f'AnalogData{i}' for i in range(12)]))

plt.figure()
plt.plot(analog_input['time'], analog_input['data'])
plt.xlabel("time (sec)")
plt.ylabel("volts")
plt.legend(['Ch. 0', 'Ch. 1', 'Ch. 2', 'Ch. 3', 'Ch. 4', 'Ch. 5',
            'Ch. 6', 'Ch. 7', 'Ch. 8', 'Ch. 9', 'Ch. 10', 'Ch. 11'])

#%% Digital Inputs
digital = load_arrow(path + '/digital-input_' + suffix + '.arrow')
digital_input = {}
digital_input['time'] = digital['Clock'].to_numpy() / meta['acq_clk_hz']
digital_input['pins'] = digital['DigitalInputs'].to_numpy().astype(np.uint8)
digital_input['buttons'] = digital['Buttons'].to_numpy().astype(np.uint16)

digital_input['pins_b'] = np.unpackbits(digital_input['pins'], bitorder='little').reshape(-1, 8).astype(bool)
digital_input['buttons_b'] = np.unpackbits(digital_input['buttons'].astype(np.uint8), bitorder='little').reshape(-1, 8).astype(bool)

line_spacing = 1.25

# Digital inputs
pins = ['Pin 0', 'Pin 1', 'Pin 2', 'Pin 3', 'Pin 4', 'Pin 5', 'Pin 6', 'Pin 7']
buttons = ['☽', '△', 'X', '✓', 'O', '☐']
labels = pins + buttons

plt.figure()
for i in range(len(pins)):
    plt.step(digital_input['time'], digital_input['pins_b'][:,i] + line_spacing * i, color='k', where='post')
for i in range(len(buttons)):
    plt.step(digital_input['time'], digital_input['buttons_b'][:,i] + line_spacing * (i + len(pins)), color='k', where='post')
plt.ylim(-0.5, len(labels) * line_spacing + 0.5)
plt.yticks(np.arange(0.5, len(labels) * line_spacing, line_spacing), labels)
plt.title('Digital Data')
plt.tight_layout()

#%% Hardware FIFO buffer use
memory_use = load_arrow(path + '/memory-monitor_' + suffix + '.arrow')

plt.figure()
plt.plot(memory_use['Clock'].to_numpy() / meta['acq_clk_hz'], memory_use['PercentUsed'].to_numpy())
plt.xlabel("time (sec)")
plt.ylabel("FIFO used (%)")
plt.title("Percent Hardware Buffer Used")

plt.show()
