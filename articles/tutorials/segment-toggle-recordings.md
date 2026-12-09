---
uid: segment-toggle-recordings
title: Segmenting Data and Manually Starting/Stopping Recording
---

In the example workflows presented in the [Data Acquisition Quick Start](xref:data-acq-quick-start),
each <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> writes its entire input stream to a
single file for the entire duration that the workflow runs. It can be useful to have more control
over when and how data is written to disk. This tutorial shows:

- [Segmenting by sample count](#segmenting-each-stream-by-sample-count): each saved data stream is
  segmented into files containing a fixed number of samples.
- [Segmenting on a timer](#segmenting-all-streams-on-a-timer): each saved data stream is segmented
  into files according to ticks of a shared timer.
- [Starting and stopping recording with a button](#start-and-stop-recording-with-a-button): writing
  each data stream is manually started and stopped by button presses on the breakout board.

The examples use a [NeuropixelsV2e Headstage](xref:np2e), and save the data of its probe A and of
its BNO055 IMU. Probe B is enabled in the configuration but not saved. To save it, copy the probe A
branch, set the `DeviceName` of its `NeuropixelsV2eData` to `HeadstageNeuropixelsV2e/NeuropixelsV2B`,
and set the `FileName` of its `DataFrameWriter` to `np2-b_.arrow`.

Before starting this tutorial, [install or update the required Bonsai
packages](xref:install-configure-bonsai#installing-packages), including the latest `OpenEphys.Onix1`
package, and review the [Quick Start Guide](xref:data-acq-quick-start) for your hardware.

## Shared workflow elements

The three workflows in this tutorial share their hardware configuration, file segmentation motif,
and their file structure.

### Hardware configuration

::: workflow
![configuration of the hardware](../../workflows/tutorials/segment-toggle-recordings/configure.bonsai)
:::

See the [NeuropixelsV2e Configuration](xref:np2e_configuration) and [Breakout Board
Configuration](xref:breakout_configuration) pages to learn more about how this works.

> [!NOTE]
> Enabling the `DigitalIO` device on the breakout board is only necessary for the third workflow,
> [Start and stop recording with a button](#start-and-stop-recording-with-a-button). You can disable
> it in the other workflows if you don't need it.

### File segmentation motif

All three workflows split each data stream into windows. A window is a stretch of a data stream with
its own start and end, at chosen points in the original stream. Consecutive windows don't overlap,
so each data frame goes into exactly one window. A <xref:Bonsai.Reactive.SelectMany> operator passes
each window to the `DataFrameWriter` in its nested workflow:

::: workflow
![the nested workflow of SaveNeuropixelsV2Segment](../../workflows/tutorials/segment-toggle-recordings/common_save-segment.bonsai)
:::

`SelectMany` subscribes a new copy of its nested workflow to each window, so each window is written
to a new file. The operator that splits the stream closes one window and opens the next in a single
step, before the next data frame arrives, so no data frame is dropped between two consecutive files
or saved in both.

The workflows differ only in the logic that determines when each window starts and ends:

- [By sample count](#segmenting-each-stream-by-sample-count): a new window starts each time the
  current one holds a set number of samples.
- [On a timer](#segmenting-all-streams-on-a-timer): a new window starts each time a shared timer
  emits.
- [With a button](#start-and-stop-recording-with-a-button): a new window starts each time a button
  hold turns recording on or off, and only the windows in which recording is on are saved.

### File structure

Each window is written to an `np2-a_N.arrow` or `bno055_N.arrow` file. `N` comes from the
`FileCount` suffix: the number of matching files already in the folder when the window starts.
`DataFrameWriter` does not produce an empty file for a window that didn't have any data, so if one
stream has no data during a window, its numbers fall out of step with those of the other streams.

When segmenting by sample count or on a timer, consecutive files of one stream are contiguous and
non-overlapping, so they can be joined back into a continuous recording, as shown in [Loading
multiple Arrow files](xref:data-frame-writer#loading-multiple-arrow-files) in [Using DataFrameWriter
to Save Data](xref:data-frame-writer).

Each run also writes `start-time_N.csv`, which holds the acquisition clock rate needed to convert
`Clock` values to seconds.

## Segmenting each stream by sample count

In this workflow, each file holds a fixed number of samples:

::: workflow
![workflow for saving NeuropixelsV2e data in segments of a fixed number of samples](../../workflows/tutorials/segment-toggle-recordings/segment-sample-count.bonsai)
:::

<xref:Bonsai.Reactive.WindowCount> starts a new window each time the current one holds `Count` data
frames. Each probe data frame holds 30 samples, set by the `BufferSize` of `NeuropixelsV2eData`, so a
`Count` of 60,000 gives windows of 1,800,000 samples: exactly one minute at 30 kHz, or about 1.4 GB
uncompressed. The BNO055 windows hold 6000 samples, about one minute at approximately 100 Hz.

> [!TIP]
> To calculate how much data a device produces, see [Data Elements](xref:data-elements).

Every file of a given data stream holds the same number of samples and has the same size, except the
last. However, streams whose sample rates are not exact multiples of each other, are imprecise, or
are not fixed (such as `DigitalInput` when the `SampleRate` of the breakout board's `DigitalIO`
device is left empty) drift apart over a long recording: files with the same `N` cover increasingly
different spans of time as `N` increases. The next workflow avoids this drift.

## Segmenting all streams on a timer

This workflow splits all streams once a minute:

::: workflow
![workflow for saving NeuropixelsV2e data in segments of a fixed duration](../../workflows/tutorials/segment-toggle-recordings/segment-fixed-duration.bonsai)
:::

<xref:Bonsai.Reactive.Timer> emits once a minute according to the value of its `Period` property.
The `NewSegment` subject shares each emission with the nested workflow contained by the
`SplitOnNewSegment` operator of each stream. `SplitOnNewSegment` is a <xref:Bonsai.Reactive.Window>
operator, which ends the current window and starts a new one each time its nested workflow emits
anything. Its nested workflow subscribes to `NewSegment`, so each stream is split each time the timer
emits:

::: workflow
![the nested workflow of SplitOnNewSegment](../../workflows/tutorials/segment-toggle-recordings/fixed-duration_split-on-new-segment.bonsai)
:::

Files with the same `N` stay aligned in time and don't drift apart. However, software timers are
not precise, so each file will likely hold a different number of samples and have a different size.

## Start and stop recording with a button

This workflow starts recording when the ◯ (circle) button on the breakout board is held for one
second, and stops recording when the button is held for one second again. Each recording period is
saved to its own set of files:

::: workflow
![workflow for starting and stopping the recording of NeuropixelsV2e data with a button](../../workflows/tutorials/segment-toggle-recordings/toggle-recording.bonsai)
:::

It works like the previous workflow, except that:

- the button, not a timer, sets the window boundaries. <xref:OpenEphys.Onix1.DigitalInput> emits
  whenever a button, switch, or digital input changes (see [Breakout Board Digital
  Inputs](xref:breakout_digital-inputs)). `ToggleRecordingOn1SecondButtonHold` turns each one-second
  hold of ◯ into a new recording state, `True` (on) or `False` (off), and publishes it to the
  `Recording` subject in place of `NewSegment`. Recording is off until the button is first held.
- `SplitRecordingPeriods` replaces `SplitOnNewSegment`. It splits each stream each time `Recording`
  emits, and passes on only the windows in which recording is on, so nothing is saved while
  recording is off.

A new set of files appears each time recording starts. Use the `Clock` values to find the gaps
between recording periods, and join the files of different periods (see [Loading multiple Arrow
files](xref:data-frame-writer#loading-multiple-arrow-files)) only if the analysis tolerates gaps in
the data.

### ToggleRecordingOn1SecondButtonHold

::: workflow
![the nested workflow of ToggleRecordingOn1SecondButtonHold](../../workflows/tutorials/segment-toggle-recordings/toggle_button-hold.bonsai)
:::

`MemberSelector` selects the `Buttons` of each sample, and
[HasFlag](xref:Bonsai.Expressions.HasFlagBuilder) is `True` while ◯ is pressed.
<xref:Bonsai.Reactive.DistinctUntilChanged> keeps only the changes: `True` when ◯ is pressed and
`False` when it is released. <xref:Bonsai.Reactive.Throttle> passes on a change only if the button
stays in that state for its `DueTime` of one second, so taps shorter than one second are ignored.
`HeldForOneSecond`, described below, then passes on only the presses held for one second, not the
releases that last at least one second. [Int](xref:Bonsai.Expressions.IntProperty) and
<xref:Bonsai.Reactive.Accumulate> count the held presses, and
[Mod](xref:Bonsai.Expressions.ModBuilder) and [Equal](xref:Bonsai.Expressions.EqualBuilder) turn the
count into `True` when it is odd and `False` when it is even.

#### HeldForOneSecond

::: workflow
![the nested workflow of HeldForOneSecond](../../workflows/tutorials/segment-toggle-recordings/toggle_held-for-one-second.bonsai)
:::

`HeldForOneSecond` is a <xref:Bonsai.Reactive.Condition> operator, which passes on a value only when
its nested workflow outputs `True`. Its nested workflow outputs its input unchanged, so only button
presses (`True`) are passed on and button releases (`False`) are ignored.

### SplitRecordingPeriods

::: workflow
![the nested workflow of SplitRecordingPeriods](../../workflows/tutorials/segment-toggle-recordings/toggle_split-recording-periods.bonsai)
:::

`SplitOnToggle` splits the stream each time `Recording` emits, so the windows alternate between off
and on, starting with off. <xref:Bonsai.Reactive.ElementIndex> pairs each window with its index,
`RecordingOn` keeps only the odd-numbered (on) windows, and `Value` takes each window back out of its
pair.

#### SplitOnToggle

::: workflow
![the nested workflow of SplitOnToggle](../../workflows/tutorials/segment-toggle-recordings/toggle_split-on-toggle.bonsai)
:::

`SplitOnToggle` is a <xref:Bonsai.Reactive.Window> operator whose nested workflow subscribes to
`Recording`.

#### RecordingOn

::: workflow
![the nested workflow of RecordingOn](../../workflows/tutorials/segment-toggle-recordings/toggle_recording-on.bonsai)
:::

`RecordingOn` is a `Condition` operator. Its nested workflow is similar to the `Mod` and `Equal`
operators at the end of the nested workflow of `ToggleRecordingOn1SecondButtonHold`: it selects the
`Index` that `ElementIndex` assigned to each window, and outputs `True` when it is odd, so
`RecordingOn` passes on only the odd-numbered windows.
