---
uid: view-ephys-data
title: Viewing Ephys and Analog Data
---

^^^
![Two separate, overlapping WaveformScope windows: one showing ephys data, and one showing an analog input with a 5 kHz sine wave](../../images/tutorials/view-ephys-data/waveform-hero.png)
^^^ Two WaveformScopes, one for each workflow in this tutorial, each in its own window. Behind, channels 16 to 44 of ephys data from a Neuropixels 2.0 probe, at a 1 s timebase. In front, one analog input of the ONIX breakout board, at a 2 ms timebase.

This tutorial shows how to use `WaveformScope` in the context of data acquisition using the
OpenEphys.Onix1 package. `WaveformScope` can visualize any multichannel data held in a matrix, and
arrays once they are converted to matrices, but this tutorial focuses on data acquired with ONIX,
such as the amplifier channels of a headstage or the analog inputs of the
[ONIX breakout board](xref:breakout_analog-io). It sets up a WaveformScope for each, then uses it to
check the signals before you record: that spikes are visible, which channels they reach, and that
no channel clips.

> [!TIP]
> Visit the
> [WaveformScope reference](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html)
> for more information on how to use the WaveformScope: every property, control, key, and mouse
> action.

The screenshots show recordings of area CA1 of mouse hippocampus with a
Neuropixels 2.0 quad-shank probe, from [DANDI:001470](https://dandiarchive.org/dandiset/001470/draft)
(Mohapatra, Leaman, Janssen, Baker, and van der Meer, CC BY 4.0), converted to microvolts and
high-pass filtered at 300 Hz. The screenshots of analog data show a function generator's sine wave
on the breakout board's first analog input.

> [!TIP]
> Although the screenshots of ephys data show pre-recorded Neuropixels data, use a
> [ProbeScope](xref:view-neuropixels-data) to view live Neuropixels data: it has features made for
> Neuropixels probes.

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the hardware that produces your data, such as a headstage on a port of the ONIX breakout
  board, and switch the port on.

## Getting started with the WaveformScope

A WaveformScope takes a matrix as its input. It expects a row for each channel and a column for
each sample, which is how OpenEphys.Onix1 organizes its ephys and analog data. When using the
WaveformScope, [select the pertinent member](xref:visualize-data#select-data-members) from the data
frame that you would like to visualize. For example, select `AmplifierData` from the
<xref:OpenEphys.Onix1.Rhd2000DataFrame> of an <xref:OpenEphys.Onix1.Rhd2164Data> node, or
`AnalogData` from the <xref:OpenEphys.Onix1.AnalogInputDataFrame> of an
<xref:OpenEphys.Onix1.AnalogInput> node.

Because WaveformScope is meant to be generic and its input data only contains amplitude values, it
can't know the data's sample rate, units, or limits. You tell it these in its properties, in the
Bonsai editor's property grid: **SampleRate**, **Scale** and **Offset**, and **SaturationLow** and
**SaturationHigh**. **HistorySize** sets the memory given to the
[record of recent samples](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#pause-and-the-record-bar),
and so how far back you can look after pausing. Each of these properties is described in the
WaveformScope's
[Input properties](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#input-properties).
They can only be set in the property grid. The workflows below set them for ONIX data.

Copy the workflow for your data into the Bonsai editor with the clipboard icon at its top right.

# [Ephys data](#tab/ephys)

This workflow shows the amplifier data of a headstage-64's RHD2164:

::: workflow
![Workflow that acquires from the RHD2164 of a headstage-64 and shows it in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope.bonsai)
:::

<div class="side-by-side wide-text">
<div>

The RHD2164 samples its 64 channels at 30 kHz, the default **SampleRate**, as unsigned 16-bit
integers, which <xref:OpenEphys.Onix1.Rhd2000DataFrame.AmplifierData> holds. The workflow changes
these properties of its WaveformScope from their defaults, which are outlined in the property grid:

1. **Scale** is 0.195 and **Offset** is 32768, which convert the RHD2164's samples to microvolts.
1. **HistorySize** is 220 MB, which holds about 30 s. The record holds each sample as a 4-byte
   floating-point number, so 30 s of 64 channels at 30 kHz takes
   64 × 30,000 × 4 × 30 = 230,400,000 bytes, or 230,400,000 ÷ 1,048,576 ≈ 219.7 MB, rounded up
   to 220.

**SaturationLow** and **SaturationHigh** are left empty, as the RHD2164's samples fill their
16-bit type.

</div>
<div>

^^^
![The properties of a WaveformScope set up for the RHD2164](../../images/tutorials/view-ephys-data/waveform-scope-properties.png)
^^^ The properties of the WaveformScope in the workflow above, with those changed from their defaults outlined. The number labels correspond to the list beside it.

</div>
</div>

The workflow leaves the RHD2164's **DspCutoff**, in the `Rhd2164` settings of the
<xref:OpenEphys.Onix1.ConfigureHeadstage64> node, at its default of `Off`. Each channel then keeps
its amplifier's DC offset, so it's drawn above or below the middle of its row, or outside it at a
small **Range**. Set **DspCutoff** to a cutoff frequency to center every channel.

# [Analog data](#tab/analog)

This workflow shows the analog inputs of the [ONIX breakout board](xref:breakout_analog-io):

::: workflow
![Workflow that acquires from the analog inputs of the breakout board and shows them in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope-analog.bonsai)
:::

<div class="side-by-side wide-text">
<div>

The breakout board samples its 12 analog channels at 100 kHz, which
<xref:OpenEphys.Onix1.AnalogInputDataFrame.AnalogData> holds. The `AnalogInput` node's `DataType`
is `Volts`, so it converts each sample to volts, using each channel's input range. The workflow
changes these properties of its WaveformScope from their defaults, which are outlined in the
property grid:

1. **SampleRate** is 100000.
1. **SaturationLow** and **SaturationHigh** are −10 and 10, the limits of each input's ±10 V range.
   Samples in volts are floating-point numbers, which have no type limits, so the WaveformScope only
   warns of clipping at limits you set. Each input's range can also be set to ±5 V or ±2.5 V, with
   the **InputRange0** to **InputRange11** properties in the `ConfigureBreakoutBoard` node's
   `AnalogIO` settings. Depending on what you record from, you might narrow the range to resolve a
   smaller signal; if you do, adjust these limits to match.
1. **HistorySize** is 138 MB, which holds about 30 s. The record holds each sample as a 4-byte
   floating-point number, so 30 s of 12 channels at 100 kHz takes
   12 × 100,000 × 4 × 30 = 144,000,000 bytes, or 144,000,000 ÷ 1,048,576 ≈ 137.3 MB, rounded up
   to 138.
1. **RangeAmplitude** is 20, so each row spans the full ±10 V input range. The default of 500 suits
   ephys data in microvolts, but would draw the `AnalogInput` node's signals, in volts, as flat
   lines.

**Scale** and **Offset** are left at 1 and 0, as the samples are already in volts.

</div>
<div>

^^^
![The properties of a WaveformScope set up for the breakout board's analog inputs](../../images/tutorials/view-ephys-data/waveform-scope-analog-properties.png)
^^^ The properties of the WaveformScope in the workflow above, with those changed from their defaults outlined. The number labels correspond to the list beside it.

</div>
</div>

---

> [!NOTE]
> Unlike ProbeScope, WaveformScope has no filters of its own. Apart from **Scale** and
> **Offset**, it draws the samples unchanged. To view filtered data, place a filter node, such as a
> <xref:Bonsai.Dsp.Butterworth>, before the WaveformScope.

[Start the workflow](xref:workflow-editor#starting-the-workflow), then double-click the
WaveformScope node to open its window. The window only opens while the workflow is running, and
you can close and reopen it at any time.

^^^
![The WaveformScope window showing 64 channels of ephys data](../../images/tutorials/view-ephys-data/waveform-scope-plain.png)
^^^ The WaveformScope window, showing 64 channels of ephys data at a 1 s timebase, with every channel fitted to the plot.

See
[WaveformScope layout](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#waveformscope-layout)
for a general description of the WaveformScope's layout.

## Using the WaveformScope

See
[Keys and mouse](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#keys-and-mouse)
in the WaveformScope reference to learn how to navigate the WaveformScope. Every control in the
window is a property of the WaveformScope node, so your changes are kept when you save the workflow.

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

### Navigating traces

Let's go through the process of inspecting 64 channels of ephys data. When displaying all channels
as traces, the plot can become too crowded to read all at once: each channel gets too few pixels to
show the contours of a spike, and the sweep writes over a moment before you can study it. Instead,
scroll to the channels of interest, enlarge them, and pause the display to hold a moment and look
back through it:

1. Turn the mouse wheel over the plot, or press <kbd>W</kbd> and <kbd>S</kbd>, to scroll through the
   channels.
1. Hold <kbd>Ctrl</kbd> and turn the wheel to make the rows taller or shorter.
1. Hold <kbd>Alt</kbd> and turn the wheel to set the range, the amplitude each row spans.
1. Press <kbd>Space</kbd> to pause the display.
1. Hold <kbd>Shift</kbd> and turn the wheel, or press <kbd>A</kbd> and <kbd>D</kbd>, to move back
   and forward in time.
1. Middle-drag to move through the channels and time at once.
1. Right-drag a box around what you want to see, such as a pair of spikes, to zoom to it.
   Right double-click to zoom all the way out.
1. Press <kbd>Space</kbd> again to resume.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/waveform-navigate.mp4" type="video/mp4">
</video>
^^^ Inspecting the spiking channels of ephys data in the order of the steps above. After the zoom out, Ctrl+D shortens the timebase back to 1 s before the display resumes.

Some of what the video does, such as changing the timebase, is explained later in this tutorial, in
[Choosing a timebase](#choosing-a-timebase).

Pausing only stops the display: ONIX keeps acquiring, and any node that saves the same data keeps
saving, so you can pause to inspect a recording without losing any of it. With the
**HistorySize** values set in the workflows above, you can step back about 30 s; the
[record bar](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#pause-and-the-record-bar)
under **Pause** shows how much there is to step back through. For more on each step, see
[Navigating the plot](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#navigating-the-plot).

### Seeing activity across channels with the heatmap

The
[heatmap](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#heatmap),
toggled with the **Heatmap** checkbox or <kbd>H</kbd>, draws each channel as a row of color
instead of a trace, black near zero and brighter the larger the signal. With **Fit** checked, all
64 channels fit on screen. Compared to traces, the heatmap lends itself particularly well to:

- Seeing which channels are active, and when.
- Telling activity on a few channels apart from artifacts and noise that reach every channel at
  once, which show as a band down every row.
- Spotting channels unlike the rest, such as dead, noisy, or offset ones.

^^^
![64 channels as a heatmap](../../images/tutorials/view-ephys-data/waveform-heatmap.png)
^^^ 64 channels as a heatmap, fitted to the plot. Spikes on channels 26 to 34 show as bright marks.

Raising the heatmap's threshold just above the noise leaves only the spikes, so the heatmap shows
which of the 64 channels are spiking, and when, as a raster plot.

^^^
![The heatmap with its threshold above the noise](../../images/tutorials/view-ephys-data/waveform-heatmap-raster.png)
^^^ The same heatmap with its threshold raised to 65 a.u., just above the noise, so that only the spikes keep their color.

### Expanding a single channel

To study one channel closely, double-click its trace to
[expand it](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#expanded-channel).
Its amplitudes are labeled in arbitrary units (a.u.), the unit **Scale** converts the samples to: a
microvolt in the ephys workflow, and a volt in the analog one.

<kbd>Q</kbd> and <kbd>E</kbd> expand the previous or next channel in its place, keeping the time in
view. When channels come from closely spaced electrodes, such as the sites of a probe or the four
wires of a tetrode, this lets you follow one spike from channel to channel, and see which channels
it reaches and how its size and shape change.

^^^
![An expanded channel at a 50 ms timebase](../../images/tutorials/view-ephys-data/waveform-expanded.png)
^^^ Channel 32 expanded at a 50 ms timebase, at 40 a.u./div (here 40 µV per division) and 5 ms/div.

### Choosing a timebase

The timebase, the time the plot spans, lets a WaveformScope show signals on very different
timescales: from milliseconds, for the shape of a spike or a fast signal, to many seconds, for slow
rhythms and how activity changes over time. Set it with **Timebase** in the
[control panel](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#control-panel),
or with the
[keys and mouse](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#keys-and-mouse).
For example, here are a 5 kHz signal and a 10 Hz signal as measured by the breakout board's analog
inputs, each at a timebase that suits it:

^^^
![Analog input 0 expanded at a 5 ms timebase, with a 5 kHz sine wave](../../images/tutorials/view-ephys-data/waveform-analog.png)
^^^ Analog input 0 expanded at a 5 ms timebase, showing each cycle of a 5 kHz sine wave.

^^^
![Analog input 0 expanded at a 0.5 s timebase, with a 10 Hz sine wave](../../images/tutorials/view-ephys-data/waveform-analog-slow.png)
^^^ Analog input 0 expanded at a 0.5 s timebase, showing five cycles of a 10 Hz sine wave.

<kbd>T</kbd> sets the longest timebase that fits in the record. With the ephys workflow's
**HistorySize** of 220 MB, which holds about 30 s of 64 channels, that's 25 s, so while paused,
<kbd>T</kbd> gives an overview of nearly all of the last 30 s, in which to find an event to zoom in
on.

### Measuring signals with cursors

[Cursors](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#cursors),
toggled with the **Cursors** checkbox or <kbd>C</kbd>, measure times and amplitudes on the selected
channel. Pause the display first, so that what you measure holds still. For example, to measure the
peak-to-peak voltage and the frequency of the 5 kHz sine wave on analog input 0:

1. Place **C0** on a peak and **C1** on the trough after it. **C1**'s **dy** is the peak-to-peak
   voltage.
1. Add a cursor, **C2**, and place it on the next peak. **C2**'s **dt** is one period, and its
   **1/dt** is the frequency.

Each reading is in the
[cursor table](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#cursor-table)
in the plot's lower left.

^^^
![Three cursors on a 5 kHz sine wave on analog input 0](../../images/tutorials/view-ephys-data/waveform-cursors.png)
^^^ Three cursors on the 5 kHz sine wave on analog input 0, at a 2 ms timebase. **C1**, on the trough after **C0**'s peak, reads a **dy** of −7.97, about 8 V peak to peak. **C2**, on the next peak, reads a **dt** of 0.2 ms and a **1/dt** of 5000 Hz.

On ephys data, the same measurements answer questions such as these:

- Place one cursor on a spike's trough and one on the baseline, and read **dy**, to see how far a
  neuron's spikes stand above the noise.
- Place a cursor on each of two spikes and read **dt**. A neuron can't fire again within its
  refractory period, of about 2 ms, so two spikes closer than that come from different neurons.
- Expand a channel, then step through its neighbors with <kbd>Q</kbd> and <kbd>E</kbd>: the cursors
  stay at their times, so you can read the same spike's size on each channel.

### Catching clipping before you record

When a signal is larger than a headstage's amplifiers or the breakout board's ADC can handle, the
channel clips: its waveform runs flat along the limit, and the signal beyond it is lost from the
recording. Spikes on a clipping channel are cut off, so their sizes and shapes are wrong. When
viewing 64 channels, it's easy to miss if one is clipping, so the WaveformScope
[warns you](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#clipping):
**CLIPPING** flashes in the plot's top right corner, and the label of each clipping channel flashes
red. The warning is only as good as the **SaturationLow** and **SaturationHigh** limits, so check
that they match your hardware, as described in
[Getting started](#getting-started-with-the-waveformscope).

^^^
![The clipping warning](../../images/tutorials/view-ephys-data/waveform-clipping.png)
^^^ The clipping warning, paused, which holds the marks steady. This recording never clipped, so for this screenshot, whose samples were already in microvolts, **SaturationLow** and **SaturationHigh** were set to −120 and 120. The limits are compared with the samples before **Scale** and **Offset** are applied, so in the ephys workflow they're in the RHD2164's raw counts.

Fix the cause of clipping before proceeding with recordings.

### Grouping channels by color

If your channels belong together in groups, such as the four of a tetrode, check **Color Groups**
and set the group size to draw each group in a shared color. See
[Control panel](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#control-panel)
in the WaveformScope reference.

^^^
![64 channels drawn in groups of 4](../../images/tutorials/view-ephys-data/waveform-groups.png)
^^^ Channels drawn in groups of 4, as for 16 tetrodes.

## More information

The
[WaveformScope reference](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html)
covers the WaveformScope in greater detail: every property, control, key, and mouse action, and how
the display is drawn.