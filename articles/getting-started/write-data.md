---
uid: write-data
title: Writing Data
---

In Bonsai, data is saved by passing it to a node that writes a specific data
type to a particular file format. These nodes are [sink
operators](https://bonsai-rx.org/docs/articles/operators.html#sink) that are
conventionally suffixed with "Writer". This article starts with
<xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter>, the recommended writer
for saving ONIX data, and then covers Bonsai's more general-purpose writers.

## DataFrameWriter

<xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> is part of the
OpenEphys.Onix1 package and is built specifically for writing ONIX data. It
accepts streams of [ONIX data frames](xref:data-elements), which almost every
[ONIX data source operator](xref:datasource) produces. For example,
<xref:OpenEphys.Onix1.AnalogInput> produces
[AnalogInputDataFrames](xref:OpenEphys.Onix1.AnalogInputDataFrame), and
<xref:OpenEphys.Onix1.MemoryMonitorData> produces
[MemoryMonitorDataFrames](xref:OpenEphys.Onix1.MemoryMonitorDataFrame).
Because of this, `DataFrameWriter` can connect directly to both:

::: workflow
![DataFrameWriter saving analog input and memory monitor data](../../workflows/getting-started/write-data/data-frame-writer.bonsai)
:::

Each `DataFrameWriter` saves everything from its respective data source,
including the name and data type of every member, to an [Apache
Arrow](https://arrow.apache.org/) file, and has an option for lossless
compression. The [DataFrameWriter tutorial](xref:data-frame-writer) covers its
usage with examples and shows how to load and plot Arrow files in Python.

## MatrixWriter

<xref:Bonsai.Dsp.MatrixWriter> was the recommended way to save
high-bandwidth ONIX data (such as analog data and ephys data) before
`DataFrameWriter` was introduced. It writes [Mats](xref:OpenCV.Net.Mat) and
single values or arrays of any [unmanaged
type](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/unmanaged-types)
(such as `int`, `double`, or `byte`) to a flat binary file exactly as it
receives them, with no header and no information about the data type or shape.
To save ONIX data, you would first have to [select the
members](xref:visualize-data#select-data-members):

::: workflow
![MatrixWriter saving analog input data and clock values](../../workflows/getting-started/write-data/matrix-writer.bonsai)
:::

To load a file, you need to know its data type, number of channels (which are
both listed on each data frame's [API page](xref:data-elements)), and how the
[Layout](xref:Bonsai.Dsp.MatrixWriter.Layout) property is set. In the workflow
above, `AnalogInput` with `DataType` set to `S16` produces 16-bit integers for
12 channels, and `Clock` values are 64-bit unsigned integers. Both writers are
set to use the default `ColumnMajor` layout. Loading in Python might look
something like:

```python
import numpy as np

analog_data = np.fromfile("analog-data_0.raw", dtype=np.int16).reshape(-1, 12)
analog_clock = np.fromfile("analog-clock_0.raw", dtype=np.uint64)
```

`MatrixWriter` has minimal overhead and works with any unmanaged type. However:
- There is no option for compression.
- Loading data requires a priori knowledge of how the data is structured.
  Loading with the wrong data type, channel count, or layout produces nonsense.
- For the purpose of saving ONIX data, using `MatrixWriter` can result in a more
  bloated workflow and a more complex file structure since each member of a data
  frame requires its own `MatrixWriter` node, each of which writes to a separate
  file.

## CsvWriter

<xref:Bonsai.IO.CsvWriter> writes each element in its input sequence as a line
of comma-separated text. It accepts any type, but it is best suited for
low-bandwidth data streams that have simple values and small structures. The
[Selector](xref:Bonsai.IO.CsvWriter.Selector) property chooses which members are
written. Setting `IncludeHeader` to `true` writes the member names as the first
line.

In the following workflow, a <xref:Bonsai.Reactive.Timestamp> operator
connected to `ConfigureBreakoutBoard` saves the time the workflow started,
along with the acquisition clock frequency and block sizes of the
<xref:OpenEphys.Onix1.ContextTask>. A second `CsvWriter` saves the `Clock`,
`BytesUsed`, and `PercentUsed` members of each
<xref:OpenEphys.Onix1.MemoryMonitorDataFrame>.

::: workflow
![CsvWriter saving acquisition metadata and memory monitor data](../../workflows/getting-started/write-data/csv-writer.bonsai)
:::

Loading in Python might look something like:

```python
import numpy as np

dt = {'names': ('time', 'acq_clk_hz', 'block_read_sz', 'block_write_sz'),
      'formats': ('datetime64[us]', 'u4', 'u4', 'u4')}
meta = np.genfromtxt("start-time_0.csv", delimiter=',', dtype=dt)

dt = {'names': ('clock', 'bytes', 'percent'),
      'formats': ('u8', 'u4', 'f8')}
memory_use = np.genfromtxt("memory-use_0.csv", delimiter=',', dtype=dt, skip_header=1)
```

When `IncludeHeader` is set to `true`, skip the first line of files by
setting `skip_header=1`.

CSV files are human-readable and can be opened in a text editor or spreadsheet
software. However, converting values to text incurs CPU overhead and produces
large files. Use `DataFrameWriter` or `MatrixWriter` for high-bandwidth data
when possible.

## VideoWriter

Bonsai has two `VideoWriter` operators, one from [Bonsai.Vision](#bonsaivision)
and one from [Bonsai.FFmpeg](#bonsaiffmpeg). Both accept
<xref:OpenCV.Net.IplImage> elements, such as the output of a
<xref:Bonsai.Vision.CameraCapture> node streaming from a USB camera, or the
`Image` member of a <xref:OpenEphys.Onix1.UclaMiniscopeV4CameraFrame>. Video
files written by either node with a supported codec can be viewed in most
mainstream video players such as [VLC](https://www.videolan.org/vlc/).

### Bonsai.Vision

The following workflow uses <xref:Bonsai.Vision.VideoWriter> from the
[Bonsai.Vision](xref:Bonsai.Vision) package:

::: workflow
![Bonsai.Vision VideoWriter saving webcam video](../../workflows/getting-started/write-data/vision-video-writer.bonsai)
:::

`VideoWriter` doesn't need to know the frame size in advance. It takes the size
and color format from the first frame it receives and resizes any later frames
that don't match. Setting `FrameSize` writes every frame at that size instead.
The [FourCC](xref:Bonsai.Vision.VideoWriter.FourCC) property selects the codec
used to encode the video:
- `FMP4` (default): lossy compression
- `MJPG`: lossy compression
- `DIB ` (with a single trailing space): no compression
- `Y800`: no compression, 8-bit greyscale only, suitable for miniscope video

### Bonsai.FFmpeg

The following workflow uses `VideoWriter` from the
[Bonsai.FFmpeg](https://github.com/bonsai-rx/ffmpeg) package, which streams
frames to [FFmpeg](https://ffmpeg.org/), a general-purpose command-line program
for encoding/decoding video and audio. FFmpeg must be installed separately and
added to your system's `PATH` before it can be used in Bonsai. Its
`OutputArguments` property is passed to FFmpeg as-is, giving more precise
control over encoding than the Bonsai.Vision writer.

::: workflow
![Bonsai.FFmpeg VideoWriter saving webcam video](../../workflows/getting-started/write-data/ffmpeg-video-writer.bonsai)
:::

This writer is intended for more advanced purposes and requires familiarity with
[FFmpeg](https://ffmpeg.org/ffmpeg.html). Test your settings and verify the
output before using this writer to save experimental data. For example, `-c:v
ffv1 -pix_fmt gray -bits_per_raw_sample 8` saves 8-bit greyscale video with
lossless compression, which is suitable for [UCLA Miniscope
v4](xref:ucla-miniscope-v4_camera) data.

## Saving video sync data

> [!TIP]
> Most scientific cameras output a sync signal. This can be connected to one of
> the breakout board's [digital inputs](xref:breakout_digital-inputs) to
> timestamp each pulse with ONIX's precise hardware clock, the same clock used
> for ephys and all other ONIX data. This allows you to align each video frame
> on the same timeline as the rest of your recording.

The following workflow combines all methods of writing data discussed thus far
into one workflow. It assumes that the camera's sync signal is connected to
digital input 0 and that the camera produces a frame for every rising edge in
that signal. It writes raw
[DigitalInputDataFrames](xref:OpenEphys.Onix1.DigitalInputDataFrame) using
`DataFrameWriter`, `Clock` values of the sync signal's rising edges using
`MatrixWriter`, timestamped acquisition parameters using `CsvWriter`, and video
data using `Bonsai.Vision.VideoWriter`:

::: workflow
![Saving webcam video, digital input data, timestamped acquisition parameters, and the clock values of camera sync pulses](../../workflows/getting-started/write-data/video-sync.bonsai)
:::

The `DataFrameWriter` saves every change on the digital input port, along with
its `Clock` data. Because `DataFrameWriter` is a sink operator, it passes data
downstream unchanged, so the rest of the chain can connect directly to it.
`HasFlag` checks the state of the sync input, `Zip` pairs that state with the
`Clock` value of the same frame, and `DistinctUntilChangedBy` keeps only the
elements when that state changes. `Condition` then keeps only the rising
edges, and `MatrixWriter` saves their `Clock` values.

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

## Next steps

Find and run an example workflow for your particular hardware in the
<xref:data-acq-quick-start>. Each example workflow saves data from every enabled
device, and each hardware section includes a Python script that shows how to
load that data. After that, check out the <xref:tutorials>, starting with the
[DataFrameWriter tutorial](xref:data-frame-writer).
