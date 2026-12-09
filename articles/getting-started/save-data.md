---
uid: save-data
title: Saving Data
---

In Bonsai, data is saved by passing it to a node that writes a specific data
type to a particular file format. These nodes are [sink
operators](https://bonsai-rx.org/docs/articles/operators.html#sink) that are
typically suffixed with "Writer". This article starts with
<xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter>, the recommended writer
for saving ONIX data, and then covers Bonsai's more general-purpose writers.

## DataFrameWriter

<xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> is built specifically
for writing ONIX data. It accepts streams of [ONIX data
frames](xref:data-elements), which almost every [ONIX data source
operator](xref:datasource) produces. For example,
<xref:OpenEphys.Onix1.AnalogInput> produces
[AnalogInputDataFrames](xref:OpenEphys.Onix1.AnalogInputDataFrame), and
<xref:OpenEphys.Onix1.MemoryMonitorData> produces
[MemoryMonitorDataFrames](xref:OpenEphys.Onix1.MemoryMonitorDataFrame).
Because of this, `DataFrameWriter` can connect directly to both of these frame
sources:

::: workflow
![DataFrameWriter saving analog input and memory monitor data](../../workflows/getting-started/save-data/data-frame-writer.bonsai)
:::

Each `DataFrameWriter` saves everything from its respective data source,
including the name and data type of every member, to an [Apache
Arrow](https://arrow.apache.org/) file, and has an option for lossless
compression. The [DataFrameWriter tutorial](xref:data-frame-writer) covers its
usage with examples and shows how to load and plot Arrow files in Python.

## MatrixWriter

<xref:Bonsai.Dsp.MatrixWriter> is a general-purpose writer from the Bonsai.Dsp
package. It accepts [Mats](xref:OpenCV.Net.Mat), arrays, and single values of
any [unmanaged
type](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/unmanaged-types)
(such as `int`, `double`, or `byte`), and appends the bytes of each element to a
[flat binary file](https://en.wikipedia.org/wiki/Binary_file) exactly as it
receives them. The file has no header: it holds only the data, with nothing to
say what type it is or how it is shaped.

`MatrixWriter` is the right choice for:
- **Data that is not an ONIX data frame.** `DataFrameWriter` only accepts
  [ONIX data frames](xref:data-elements). The output of a processing step,
  such as a filtered `Mat` from Bonsai.Dsp, or a value computed in the
  workflow, such as the camera sync times in the [video alignment
  example](#example-aligning-video-with-onix-data) below, has to be saved with
  another writer.
- **The simplest possible file.** Any language can read a flat binary file with
  one call, such as `numpy.fromfile` in Python or `fread` in MATLAB, without an
  extra library.

To save part of an ONIX data frame with `MatrixWriter`, [select the
member](xref:visualize-data#select-data-members) to save and connect a
`MatrixWriter` to each one:

::: workflow
![MatrixWriter saving analog input data and clock values](../../workflows/getting-started/save-data/matrix-writer.bonsai)
:::

The second line of the workflow, which sends a sawtooth wave to
<xref:OpenEphys.Onix1.AnalogOutput>, isn't needed to save data. It loops a
sawtooth pattern from analog output 0 to analog input 0 so the resulting plot
isn't just showing all channels floating. To plot an external signal instead,
set `Direction0` to "Input" in the BreakoutBoard configuration node, remove the
second branch, and connect your signal to any of the analog inputs.

To load the files, you need to know each one's data type and channel count
(both are listed on each data frame's [API page](xref:data-elements)), and how
the [Layout](xref:Bonsai.Dsp.MatrixWriter.Layout) property was set. In the
workflow above, `AnalogInput` with `DataType` set to `Volts` produces 32-bit
floats for 12 channels, `Clock` values are 64-bit unsigned integers, and both
writers use the default `ColumnMajor` layout, which interleaves the channels
sample by sample:

```python
import numpy as np
import matplotlib.pyplot as plt

analog_data = np.fromfile("analog-data_0.raw", dtype=np.float32).reshape(-1, 12)
analog_clock = np.fromfile("analog-clock_0.raw", dtype=np.uint64)

plt.figure()
plt.plot(analog_clock / 250_000_000, analog_data) # divide by acquisition clock rate (Hz)
plt.xlabel("time (seconds)")
plt.ylabel("volts")
plt.legend([f"Ch. {i}" for i in range(12)])
plt.show()
```

Compared with `DataFrameWriter`, saving ONIX data with `MatrixWriter` has
these drawbacks:
- **The files do not describe themselves.** `DataFrameWriter` stores the name
  and type of every column in the file. A `MatrixWriter` file must be read with
  the right data type, channel count, and layout, which have to be recorded
  somewhere else. A wrong guess still loads without error, but the values are
  meaningless.
- **One file per member.** `DataFrameWriter` writes every member of a data
  frame, including `Clock`, `HubClock`, and each channel, to named columns in
  one file. With `MatrixWriter`, each member needs its own selector, writer
  node, and file, and these files have to be kept together and matched up when
  loading.
- **No compression.** `DataFrameWriter` can compress its files losslessly with
  [Zstandard](https://github.com/facebook/zstd).

## CsvWriter

<xref:Bonsai.IO.CsvWriter> writes each element in its input sequence as a line
of comma-separated text. It accepts any type, but it is best suited for
low-bandwidth data streams that have simple values and small structures. The
[Selector](xref:Bonsai.IO.CsvWriter.Selector) property chooses which members are
written. Setting `IncludeHeader` to `true` writes the member names as the first
line.

In the following workflow, a <xref:Bonsai.Reactive.Timestamp> operator connected
to `ConfigureBreakoutBoard` saves the time the workflow started. Its `Selector`
picks the `AcquisitionClockHz`, `BlockReadSize`, and `BlockWriteSize` members of
the <xref:OpenEphys.Onix1.ContextTask>, so only those acquisition parameters are
written alongside the timestamp. A second
`CsvWriter` saves the `Clock`, `BytesUsed`, and `PercentUsed` members of each
<xref:OpenEphys.Onix1.MemoryMonitorDataFrame>.

::: workflow
![CsvWriter saving acquisition metadata and memory monitor data](../../workflows/getting-started/save-data/csv-writer.bonsai)
:::

Loading in Python and plotting memory use might look like:

```python
import numpy as np
import matplotlib.pyplot as plt

dt = {'names': ('time', 'acq_clk_hz', 'block_read_sz', 'block_write_sz'),
      'formats': ('datetime64[us]', 'u4', 'u4', 'u4')}
meta = np.genfromtxt("start-time_0.csv", delimiter=',', dtype=dt, skip_header=1)

dt = {'names': ('clock', 'bytes', 'percent'),
      'formats': ('u8', 'u4', 'f8')}
memory_use = np.genfromtxt("memory-use_0.csv", delimiter=',', dtype=dt)

plt.figure()
plt.plot(memory_use['clock'] / meta['acq_clk_hz'], memory_use['percent'])
plt.xlabel("time (seconds)")
plt.ylabel("percentage of memory used")
plt.show()
```

Each column in a CSV file corresponds to one member listed in the writer's
`Selector`, in the same order, so the `dtype` fields line up with the selected
members. `skip_header=1` skips the first line of `start-time_0.csv`, which holds
the column names because `IncludeHeader` is set to `true` on that writer.
`memory-use_0.csv` has no header line, so it is loaded without `skip_header`.

Memory use should stay near zero
during typical operation. See the [Memory Monitor](xref:breakout_memory-monitor)
page for what this value means.

CSV files are human-readable and can be opened in a text editor or spreadsheet
software. However, converting values to text incurs CPU overhead and produces
large files. Use `DataFrameWriter` or `MatrixWriter` for high-bandwidth data
when possible.

## VideoWriter

<xref:Bonsai.Vision.VideoWriter>, from the [Bonsai.Vision](xref:Bonsai.Vision)
package, writes <xref:OpenCV.Net.IplImage> elements to a video file. Its input
can be, for example, the output of a <xref:Bonsai.Vision.CameraCapture> node
streaming from a USB camera, or the `Image` member of a
<xref:OpenEphys.Onix1.UclaMiniscopeV4CameraFrame>. Files written with a
supported codec play in most video players, such as
[VLC](https://www.videolan.org/vlc/).

::: workflow
![Bonsai.Vision VideoWriter saving webcam video](../../workflows/getting-started/save-data/video-writer.bonsai)
:::

Running this workflow requires a webcam or other video source that
`CameraCapture` can open.

`VideoWriter` doesn't need to know the frame size in advance. It takes the size
and color format from the first frame it receives and resizes any later frames
that don't match. Setting `FrameSize` writes every frame at that size instead.
The [FourCC](xref:Bonsai.Vision.VideoWriter.FourCC) property selects the codec
used to encode the video:
- `FMP4` (default): lossy compression
- `MJPG`: lossy compression
- `DIB ` (with a single trailing space): no compression
- `Y800`: no compression, 8-bit greyscale only, suitable for miniscope video

For finer control over encoding, see the Bonsai.FFmpeg `VideoWriter` under
[Other writers](#other-writers).

## Example: aligning video with ONIX data

A real recording usually needs several of these writers, each saving the data
it suits. This example records video that can be aligned with ONIX data.

Most scientific cameras output a sync signal that pulses once per frame.
Connecting it to one of the breakout board's [digital
inputs](xref:breakout_digital-inputs) timestamps each pulse with the ONIX
acquisition clock, the same clock that timestamps ephys and all other ONIX
data, so each video frame can be placed on the same timeline as the rest of the
recording. The workflow below assumes that the sync signal is connected to
digital input 0 and that the camera captures one frame for each rising edge.
It saves:
- the video, with `Bonsai.Vision.VideoWriter`
- every [DigitalInputDataFrame](xref:OpenEphys.Onix1.DigitalInputDataFrame),
  with `DataFrameWriter`
- the `Clock` value of each rising edge of the sync signal, one per video frame,
  with `MatrixWriter`, because these values are computed in the workflow and are
  not data frames
- the time the workflow started and the acquisition parameters, with
  `CsvWriter`
- every [MemoryMonitorDataFrame](xref:OpenEphys.Onix1.MemoryMonitorDataFrame),
  with `DataFrameWriter`

::: workflow
![Saving webcam video, digital input data, timestamped acquisition parameters, memory monitor data, and the clock values of camera sync pulses](../../workflows/getting-started/save-data/video-sync.bonsai)
:::

The digital input `DataFrameWriter` saves every change on the digital input
port, along with its `Clock` data. Because `DataFrameWriter` is a sink
operator, it passes data downstream unchanged, so the rest of the chain can
connect directly to it. `HasFlag` checks the state of the sync input, `Zip`
pairs that state with the `Clock` value of the same frame, and
`DistinctUntilChangedBy` keeps only the elements when that state changes.
`Condition` then keeps only the rising edges, and `MatrixWriter` saves their
`Clock` values.

> [!TIP]
> To avoid accidentally overwriting data, leave `Overwrite` set to `false` and
> set each writer's `Suffix` property to `FileCount` or `Timestamp`. `FileCount`
> appends the number of existing files with the same name (`0`, `1`, `2`, …),
> and `Timestamp` appends the time the file was created. Ending the file name
> with an underscore, such as `analog-data_.raw`, separates the suffix from the
> name.

<!-- - Visit the tutorial on segmenting data -->
<!-- the above comment is pending the existence of a tutorial on segmenting data -->
<!-- once that tutorial is available, we can bullet point this tip admonition or make it its own section "Recording tips" -->

## Other writers

These writers are available but not as commonly used as the ones described
above:
- <xref:Bonsai.Vision.SaveImage> saves each image as a separate file, such
  as a `.png`, which is useful for occasional snapshots.
- <xref:Bonsai.Vision.ImageWriter> writes the raw pixels of each
  <xref:OpenCV.Net.IplImage> to a flat binary file, like `MatrixWriter` does for
  `Mats`.
- <xref:Bonsai.Audio.AudioWriter> writes `Mats` of samples to a `.wav` file.
- `VideoWriter` from the [Bonsai.FFmpeg](https://github.com/bonsai-rx/ffmpeg)
  package gives finer control over how video is saved than the Bonsai.Vision
  `VideoWriter` by exposing [FFmpeg](https://ffmpeg.org/)'s encoding options
  directly.

## Next steps

Find and run an example workflow for your particular hardware in the
<xref:data-acq-quick-start>. Each example workflow saves data from every enabled
device, and each hardware section includes a Python script that shows how to
load that data. After that, check out the <xref:tutorials>, starting with the
[DataFrameWriter tutorial](xref:data-frame-writer).
