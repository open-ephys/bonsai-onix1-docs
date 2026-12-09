---
uid: segment-toggle-recordings
title: Segmenting Recordings
---

In the example workflows presented in the [Data Acquisition Quick Start](xref:data-acq-quick-start),
each <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> writes its entire input stream to a
single file for the entire duration that the workflow runs. It can be useful to have more control
over when and how data is written to disk. This tutorial shows three ways to control when recording
files start and stop:

- [New files every N samples](#new-files-every-n-samples): a new file is started for each data
  stream each time the current one holds a fixed number of samples.
- [New files on a timer](#new-files-on-a-timer): a new file is started for every data stream on each
  tick of a shared timer.
- [Starting and stopping recording with a button](#starting-and-stopping-recording-with-a-button):
  recording of every data stream is started and stopped by pressing a button on the breakout board.

The examples use only the breakout board, and save the data of its [analog
inputs](xref:breakout_analog-io) and [digital inputs](xref:breakout_digital-inputs). The same
approach works for the data of any device.

Before starting this tutorial, [install or update the required Bonsai
packages](xref:install-configure-bonsai#installing-packages), including the latest `OpenEphys.Onix1`
package, and review the [Quick Start Guide](xref:data-acq-quick-start) for your hardware.

## New files every N samples

This workflow starts a new file for each data stream each time the current file holds a fixed number
of samples:

::: workflow
![workflow for saving analog input data in segments of a fixed number of samples](../../workflows/tutorials/segment-toggle-recordings/segment-sample-count.bonsai)
:::

The first row configures the breakout board and starts acquisition. See [Breakout Board
Configuration](xref:breakout_configuration) to learn more about how this works. `CsvWriter`
saves `start-time_N.csv` when the workflow starts. It holds the acquisition clock rate needed to
convert `Clock` values to seconds. There is only one of these files, because every segment comes
from the same run of the workflow on the same hardware.

<xref:Bonsai.Reactive.WindowCount> splits the analog input stream into consecutive,
non-overlapping windows of `Count` data frames. `SaveAnalogInputSegment` is a
<xref:Bonsai.Reactive.SelectMany> operator, which writes each window to a new file with the
`DataFrameWriter` in its nested workflow:

::: workflow
![the nested workflow of SaveAnalogInputSegment](../../workflows/tutorials/segment-toggle-recordings/common_save-segment.bonsai)
:::

Each data frame goes into exactly one window, so no data is dropped between consecutive files or
saved in both, and the files can be joined back into a continuous recording (see [Loading multiple
Arrow files](xref:data-frame-writer#loading-multiple-arrow-files)). The files are named
`analog-input_N.arrow`, where `N` comes from the `FileCount` suffix: the number of matching files
already in the folder when the window starts.

Each analog input data frame holds 100 samples, set by the `BufferSize` of `AnalogInput`, so a
`Count` of 1000 gives windows of 100,000 samples: exactly one second at 100 kHz, or about 4 MB
uncompressed.

> [!TIP]
> To calculate how much data a device produces, see [Data Elements](xref:data-elements).

Every file holds the same number of samples and has the same size, except the last. If you save
several streams this way, each with its own `WindowCount`, they drift apart over a long recording if
their sample rates are not exact multiples of each other, are imprecise, or are not fixed (such as
`DigitalInput` when the `SampleRate` of the breakout board's `DigitalIO` device is left empty):
files with the same `N` cover increasingly different spans of time as `N` increases. The next
workflow avoids this drift.

## New files on a timer

This workflow is the same as the [previous one](#new-files-every-n-samples), except that a timer
splits all streams at the same moments, once a second. It saves the digital inputs as well as the
analog inputs:

::: workflow
![workflow for saving breakout board data in segments of a fixed duration](../../workflows/tutorials/segment-toggle-recordings/segment-fixed-duration.bonsai)
:::

<xref:Bonsai.Reactive.Timer> emits once a second, set by its `Period`, and the `NewSegment` subject
shares each emission with every stream. In place of `WindowCount`, each stream is split by
`SplitOnNewSegment`, a <xref:Bonsai.Reactive.Window> operator that starts a new window each time its
nested workflow emits. Its nested workflow subscribes to `NewSegment`:

::: workflow
![the nested workflow of SplitOnNewSegment](../../workflows/tutorials/segment-toggle-recordings/fixed-duration_split-on-new-segment.bonsai)
:::

The files are named `analog-input_N.arrow` and `digital-input_N.arrow`. The windows of all streams
stay aligned in time and don't drift apart. However, software timers are not precise, so each file
will likely hold a different number of samples and have a different size.

<!-- HTML rather than "> [!NOTE]": DocLinkChecker rejects tables in blockquotes -->
<div class="NOTE">
<h5>Note</h5>

The digital input files will probably not be numbered in step with the analog input files. `N`
counts the files a stream has already written, and `DataFrameWriter` does not write a file for a
window without data. `DigitalInput` emits only when an input changes, so a second without changes
produces no digital input file. For example, if the digital inputs change only during seconds 0 and
5:

| Second | Analog input file                                | Digital input file      |
|--------|--------------------------------------------------|-------------------------|
| 0      | `analog-input_0.arrow`                           | `digital-input_0.arrow` |
| 1–4    | `analog-input_1.arrow` to `analog-input_4.arrow` | none                    |
| 5      | `analog-input_5.arrow`                           | `digital-input_1.arrow` |

No timing information is lost: every sample in an Arrow file holds its `Clock` value, so the files
of different streams can always be matched in time. To name the files by the time they were created
instead, set the `Suffix` of each `DataFrameWriter` to `Timestamp`.

</div>

## Starting and stopping recording with a button

This workflow starts recording when the ◯ (circle) button on the breakout board is pressed, and
stops recording when the button is pressed again. Each recording period is saved to its own file:

::: workflow
![workflow for starting and stopping the recording of analog input data with a button](../../workflows/tutorials/segment-toggle-recordings/toggle-recording.bonsai)
:::

It is the same as the [previous workflow](#new-files-on-a-timer), except that presses of ◯, not a
timer, split the analog input stream, and only every other window is saved. Splitting at each press,
rather than gating the data, gives each recording period its own file.

<xref:OpenEphys.Onix1.DigitalInput> emits whenever a button, switch, or digital input changes (see
[Breakout Board Digital Inputs](xref:breakout_digital-inputs)). `CirclePressed` emits each time ◯ is
pressed, ignoring releases and changes of the other inputs, and the `ToggleRecording` subject shares
each press in place of `NewSegment`:

::: workflow
![the nested workflow of CirclePressed](../../workflows/tutorials/segment-toggle-recordings/toggle_circle-pressed.bonsai)
:::

`SplitRecordingPeriods` replaces `SplitOnNewSegment`:

::: workflow
![the nested workflow of SplitRecordingPeriods](../../workflows/tutorials/segment-toggle-recordings/toggle_split-recording-periods.bonsai)
:::

`SplitOnToggle` is a <xref:Bonsai.Reactive.Window> operator whose nested workflow subscribes to
`ToggleRecording`, so it starts a new window at each press:

::: workflow
![the nested workflow of SplitOnToggle](../../workflows/tutorials/segment-toggle-recordings/toggle_split-on-toggle.bonsai)
:::

Recording is off until the first press, and each press turns it on or off, so the windows alternate:

| Window | Runs from                       | Recording |
|--------|---------------------------------|-----------|
| 0      | start of acquisition to press 1 | off       |
| 1      | press 1 to press 2              | on        |
| 2      | press 2 to press 3              | off       |
| 3      | press 3 to press 4              | on        |

<xref:Bonsai.Reactive.ElementIndex> numbers the windows, and `RecordingOn` passes on only the
odd-numbered ones:

::: workflow
![the nested workflow of RecordingOn](../../workflows/tutorials/segment-toggle-recordings/toggle_recording-on.bonsai)
:::

`Value` then takes each window back out of the numbered pair that `ElementIndex` made, so that
`SaveAnalogInputSegment` can save it.

A new file appears each time recording starts. Use the `Clock` values to find the gaps
between recording periods, and join the files of different periods (see [Loading multiple Arrow
files](xref:data-frame-writer#loading-multiple-arrow-files)) only if the analysis tolerates gaps in
the data.
