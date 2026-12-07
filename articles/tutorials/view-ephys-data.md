---
uid: view-ephys-data
title: Viewing Ephys and Analog Data
---

This tutorial shows how to view live, multichannel analog data with the `WaveformScope` visualizer
node. A WaveformScope can be applied to any source of multichannel waveforms, such as the amplifier
of a headstage or the analog inputs of the ONIX breakout board. The tutorial sets up a WaveformScope
for both of these sources and describes its GUI, then explains how to use its features to inspect
the data.

The WaveformScope is part of the `OpenEphys.EphysVisualization.Design` package, which comes with
`OpenEphys.Onix1.Design`. Its
[documentation](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html)
describes every property, control, key, and mouse action in full.

> [!TIP]
> For Neuropixels probes, use a ProbeScope instead, which draws the probe beside its channels'
> waveforms. See [Viewing Neuropixels Data](xref:view-neuropixels-data).

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

The screenshots show 64 channels of a recording of area CA1 of mouse hippocampus with a
Neuropixels 2.0 quad-shank probe, from [DANDI:001470](https://dandiarchive.org/dandiset/001470/draft)
(Mohapatra, Leaman, Janssen, Baker, and van der Meer, CC BY 4.0), converted to microvolts and
high-pass filtered at 300 Hz.

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the hardware that produces your data, such as a headstage on a port of the ONIX breakout
  board, and switch the port on.

## Getting started with the WaveformScope

A WaveformScope shows the data of the node it follows, so it goes after the node that produces the
data. It takes a matrix with a row for each channel and a column for each sample, rather than a
whole [ONIX data frame](xref:data-elements), so
[select the member](xref:visualize-data#select-data-members) of the data frame that holds the
samples, such as `AmplifierData` from an <xref:OpenEphys.Onix1.Rhd2164Data> node or `AnalogData`
from an <xref:OpenEphys.Onix1.AnalogInput> node.

Because a WaveformScope accepts data from any device, it can't know the data's sample rate, units,
or limits. You tell it these in its properties, in the Bonsai editor's property grid:

- **SampleRate** is the rate at which each channel is sampled, which sets the time axis.
- **Scale** and **Offset** convert each sample into the units drawn:
  (sample − **Offset**) × **Scale**.
- **SaturationLow** and **SaturationHigh** are the sample values at which a channel clips. Left
  empty, they are the limits of the data's integer type. Floating-point data is only checked for
  clipping if you set them.
- **HistorySize** is the memory, in megabytes, set aside for the record of recent samples, which
  [lets you look back](#the-live-view-and-the-record) at the signals after pausing.

Unlike a ProbeScope, a WaveformScope has no filters of its own: apart from **Scale** and
**Offset**, it draws the samples unchanged. To view filtered data, place a filter node, such as a
<xref:Bonsai.Dsp.Butterworth>, before the WaveformScope.

Copy the workflow for your data into the Bonsai editor with the clipboard icon at its top right.

# [Ephys data](#tab/ephys)

This workflow shows the amplifier data of a headstage-64's RHD2164:

::: workflow
![Workflow that acquires from the RHD2164 of a headstage-64 and shows it in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope.bonsai)
:::

<div class="side-by-side wide-text">
<div>

Its WaveformScope's properties are set for the RHD2164:

1. **SampleRate** is 30000, the default. An **Offset** of 32768 and a **Scale** of 0.195 give
   microvolts.
1. **SaturationLow** and **SaturationHigh** are empty, as the RHD2164's samples fill their unsigned
   16-bit type.
1. **HistorySize** is 512 MB, the default. The record holds each sample as a 4-byte floating-point
   number, so 64 channels at 30 kHz take 64 × 30,000 × 4 = 7,680,000 bytes per second, and
   512 MB (512 × 1,048,576 bytes) holds about 70 s.
1. **ColorGroupingEnabled** and **ColorGrouping** draw neighboring channels in a shared color. See
   [Colors and color groups](#colors-and-color-groups).

</div>
<div>

^^^
![The properties of a WaveformScope set up for the RHD2164](../../images/tutorials/view-ephys-data/waveform-scope-properties.png)
^^^ The properties of the WaveformScope in the workflow above. The number labels correspond to the list beside it.

</div>
</div>

# [Analog data](#tab/analog)

This workflow shows the analog inputs of the [ONIX breakout board](xref:breakout_analog-io):

::: workflow
![Workflow that acquires from the analog inputs of the breakout board and shows them in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope-analog.bonsai)
:::

<!-- TODO: add a screenshot of the WaveformScope showing analog data, and one of its properties -->

The breakout board samples its 12 analog channels at 100 kHz. The `AnalogInput` node's `DataType`
is `Volts`, so it converts each sample to volts, using each channel's input range. Its
WaveformScope's properties are set to match:

1. **SampleRate** is 100000. **Scale** is 1 and **Offset** is 0, as the samples are already in
   volts.
1. **SaturationLow** and **SaturationHigh** are −5 and 5. Samples in volts are floating-point
   numbers, which have no type limits, so the WaveformScope only warns of clipping at limits you
   set. The input range here is ±10 V; the ±5 V limits are an example, such as for signals you
   expect to stay within ±5 V.
1. **HistorySize** is 138 MB, which holds about 30 s. The record holds each sample as a 4-byte
   floating-point number, so 30 s of 12 channels at 100 kHz takes
   12 × 100,000 × 4 × 30 = 144,000,000 bytes, or 144,000,000 ÷ 1,048,576 ≈ 137.3 MB, rounded up
   to 138.

---

[Start the workflow](xref:workflow-editor#starting-the-workflow), then double-click the
WaveformScope node to open its window. The window only opens while the workflow is running, and
you can close and reopen it at any time.

<!-- TODO: replace with a screenshot with the three areas below outlined and numbered -->

^^^
![The WaveformScope window showing 64 channels of high-pass filtered data](../../images/tutorials/view-ephys-data/waveform-scope-plain.png)
^^^ The WaveformScope window, showing 64 channels of ephys data at a 1 s timebase and a 250 µV range, with every channel fitted to the plot. The number labels correspond to the list below.

The window has three areas:

1. [The plot](#the-plot), where each channel's waveform is drawn in a row.
1. [The control panel](#the-control-panel), which sets how the data is drawn.
1. **Pause**, which pauses the display, and the record bar below it, which shows how much of the
   [record](#the-live-view-and-the-record) is filled.

Almost everything in the window can also be done from the keyboard and mouse. See
[Keys and mouse](#keys-and-mouse).

### The plot

The plot draws each channel's waveform in a row, against time. Around the waveforms, it shows where
you are in the data:

- **Channel labels** run down the left. The label of the channel under the mouse cursor is filled
  in its trace color, and the label of the selected channel, which the
  [cursors](#measuring-with-cursors) measure, is boxed. Hidden channels' labels are dimmed. When the
  rows are shorter than the labels, only every 2nd, 5th, or 10th channel is labeled.
- **Time labels** run along the top. While live, they show the time since the start of the sweep.
  While paused, they show the time before the moment you paused.
- **The sweep cursor**, a yellow line, marks where new samples are being drawn or, while paused,
  where the display stopped. While paused, the plot right of it, which shows the previous sweep, is
  darkened.
- **Divisions**, dim dotted lines, divide the plot into ten divisions of time.
- **The time scroll bar**, below the plot, shows where the view sits in the record. While paused,
  drag it to move through time.
- **The readout**, in the lower right, gives the channel, time, and amplitude under the mouse
  cursor.
- **The maximize button**, in the top right corner, or <kbd>M</kbd>, gives the plot the whole
  window. **CLIPPING** flashes beside it when a channel [clips](#clipping-warnings).

### The control panel

^^^
![The WaveformScope's control panel with numbered controls](../../images/tutorials/view-ephys-data/waveform-control-panel.png)
^^^ The WaveformScope's control panel. The number labels correspond to the list below.

1. **Timebase (s)** sets the time the plot spans. See [The timebase](#the-timebase).
1. **Chan. Height (px)**, **Fit**, and **Range** set the row height and the amplitude each row
   spans (**Color** in the heatmap). See [Range and row height](#range-and-row-height).
1. **Palette** sets the trace colors. See [Colors and color groups](#colors-and-color-groups).
1. **Color Groups** draws neighboring channels in a shared color, in groups of the size beside it.
1. **Heatmap**, **Cursors**, and **Clipping** turn on [the heatmap](#the-heatmap),
   [the cursors](#measuring-with-cursors), and [clipping warnings](#clipping-warnings).
1. **Pause** pauses the display. The bar shows how full the [record](#the-live-view-and-the-record)
   is.

The arrow beside **Control Panel** collapses the panel. Number fields, such as **Timebase** and
**Range**, take effect when you leave the field, by pressing <kbd>Enter</kbd> or clicking
elsewhere.

### Keys and mouse

The WaveformScope is meant to be driven while you watch the data, with your left hand near
<kbd>W</kbd>, <kbd>A</kbd>, <kbd>S</kbd>, and <kbd>D</kbd> and your right hand on the mouse, so you
can pause on an event and zoom in on it in a few seconds. The keys and mouse follow one scheme:

- <kbd>W</kbd> and <kbd>S</kbd>, and the wheel, move through the channels. <kbd>A</kbd> and
  <kbd>D</kbd>, and <kbd>Shift</kbd>+wheel, move through time while paused.
- <kbd>Shift</kbd> makes a move larger: most of a screen.
- <kbd>Ctrl</kbd> zooms: with <kbd>W</kbd> and <kbd>S</kbd>, or the wheel, the row height, and with
  <kbd>A</kbd> and <kbd>D</kbd>, or <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+wheel, the timebase.
- <kbd>Alt</kbd> sets the range, with <kbd>W</kbd> and <kbd>S</kbd>, the wheel, or a vertical drag.

| Key | Action |
| :--- | :--- |
| <kbd>Space</kbd> | Pause or resume the display |
| <kbd>T</kbd> | Set the longest timebase |
| <kbd>F</kbd> | Fit every channel into the plot, or stop fitting |
| <kbd>H</kbd> | Switch between traces and the heatmap |
| <kbd>X</kbd>, <kbd>Q</kbd>, <kbd>E</kbd> | Expand or collapse the selected channel; select, or expand, the previous or next channel |
| <kbd>C</kbd> | Show or hide the cursors |
| <kbd>←</kbd>, <kbd>→</kbd> | Step the active cursor by a pixel column, or ten with <kbd>Shift</kbd> |
| <kbd>+</kbd>, <kbd>−</kbd> or <kbd>Delete</kbd> | Add a cursor, or remove the active one |
| <kbd>M</kbd> | Give the plot the whole window, or restore the layout |
| <kbd>Esc</kbd> | Clear the selection, or cancel a zoom box |

| Mouse | Action |
| :--- | :--- |
| Right-drag | Zoom to the box dragged |
| Right double-click | Zoom all the way out |
| Middle-drag | Grab the plot and move it through the channels and, while paused, time |
| Double-click a channel | Expand or collapse it |
| Click a trace | Select its channel, which the cursors measure |
| Click or drag along the channel labels | Show channels; with <kbd>Shift</kbd>, hide them |
| Drag a cursor's line | Move the cursor |

Keys are ignored while you type in a field. For every key and gesture, with when each applies, see
[Keys and mouse](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#keys-and-mouse)
in the WaveformScope's documentation.

### Where settings are saved

Every control in the window is a property of the WaveformScope node, and the two are linked: a
change in the window shows in the property grid at once, and the other way around. There's no OK
or Cancel; changes apply as you make them.

| What | Saved |
| :--- | :--- |
| The settings: the controls in the control panel, hidden channels, and the properties in the property grid | With the workflow, as the WaveformScope node's properties, when you save the workflow in the Bonsai editor |
| The view: whether the display is paused, where it's scrolled and zoomed to, the expanded and selected channels, the cursors, and the record | Not saved |

## Using the WaveformScope

### The live view and the record

When the window opens, the waveforms start sweeping across the plot from left to right, as on an
oscilloscope, with each sweep drawing over the last. You'll also notice the bar under **Pause**
filling up, and **Record Length** counting the seconds beside it, out of the seconds the record can
hold.

<!-- TODO: add a close-up of Pause, the record bar, and Record Length while the record is filling -->

That bar shows the record, which keeps the samples the WaveformScope receives, not just the picture
on the screen. This is what makes pausing useful. When you pause the display, you don't get a
frozen picture: the WaveformScope redraws the plot from the record, so you can scroll back through
the recent signals, and zoom in on them in full detail, even though they arrived before you paused.

Each pixel column of the plot is drawn from the minimum and maximum of the samples it covers, so a
brief spike stays visible even when the plot spans seconds. Zooming in spreads the samples over more
pixels, until each sample has a pixel of its own.

1. Press <kbd>Space</kbd>, or click **Pause**, to pause the display. Pausing only stops the
   display: the workflow keeps acquiring, and nodes after the WaveformScope, such as one that
   saves the data, keep receiving it.
1. Press <kbd>Space</kbd> again to resume.

While the display is paused, the record stops filling, so the signals you're inspecting stay put.
When you resume, the record clears and starts filling again. Once it is full, the oldest samples are
dropped as new ones arrive, so it always holds the most recent signals. How long that is depends on
**HistorySize**, as described in [Getting started](#getting-started-with-the-waveformscope).

### Navigating the plot

With many channels, the plot is too crowded to read all at once: each channel gets too few pixels
to show a spike's shape, and the sweep writes over a moment before you can study it. Instead,
scroll to the channels of interest, enlarge them, and pause the display to hold a moment and look
back through it.

A typical inspection goes like this. You notice something on a few channels, such as a burst of
spikes or an artifact. You pause before it's overwritten, step back in time to find it, and drag a
box around it to zoom in, so that it fills the plot. When you're done, a right double-click zooms
all the way out again.

1. Turn the mouse wheel over the plot to scroll through the channels.
1. Hold <kbd>Ctrl</kbd> and turn the wheel to make the rows taller or shorter.
1. Hold <kbd>Alt</kbd> and turn the wheel to set the range, the amplitude each row spans.
1. Press <kbd>Space</kbd> to pause the display.
1. Hold <kbd>Shift</kbd> and turn the wheel, or press <kbd>A</kbd> and <kbd>D</kbd>, to move back
   and forward in time.
1. Right-drag a box to zoom to it: the time it spans fills the plot's width, and the channels it
   touches fill its height. Right double-click to zoom all the way out.
1. Press <kbd>Space</kbd> again to resume.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/waveform-navigate.mp4" type="video/mp4">
</video>
^^^ Navigating a WaveformScope's plot, in the order of the steps above.

A middle-drag grabs the plot and moves it through the channels and, while paused, through time, both
at once. While live, a zoom box only zooms the channels, since the sweep moves under it.

Channels you don't need, such as unconnected or noisy ones, only take up room. Hide them by
<kbd>Shift</kbd>+clicking their labels, or <kbd>Shift</kbd>+dragging along several. Click or drag
along the labels again to show them. Hidden channels stay hidden when you save the workflow, and
don't raise [clipping warnings](#clipping-warnings).

### The expanded channel

To study one channel closely, expand it: double-click its trace, or select it and press
<kbd>X</kbd>. It then fills the whole plot, like the screen of an oscilloscope. Labels down the left
give the amplitude of each division, and its name in the top left gives the amplitude and time per
division, so you can read a spike's size and duration straight off the plot.

Within the range, you can magnify the expanded channel to look at small details, such as the shape
of a spike's trough. The wheel moves the view up and down its amplitudes,
<kbd>Ctrl</kbd>+wheel magnifies it about the mouse cursor, and a right-drag zooms to a box.

<kbd>Q</kbd> and <kbd>E</kbd> expand the previous or next channel in its place, keeping the time in
view. On closely spaced electrodes, this lets you follow one spike from channel to channel, and see
which channels it reaches and how its shape changes. Double-click again, or press <kbd>X</kbd>, to
collapse it and return to the view from before.

### The heatmap

A stack of traces shows each channel's waveform, but makes it hard to see patterns that span many
channels at once. The heatmap draws each channel as a row of color instead of a trace. Values near
zero are black. Negative values are drawn in blues and positive ones in reds, brighter the larger
they are, until at the ends of the range they fade to light blue and light yellow, which look nearly
white. Spikes are negative, so large spikes show as light blue to white marks. Every channel fits
on screen at a row height where traces would be unreadable, and patterns across channels stand
out:

- A spike seen on several neighboring channels shows as one bright mark spanning their rows, so
  you can see which channels a unit reaches.
- Slow waves that travel across neighboring channels show as bands that slant across the rows.
- A channel unlike its neighbors, such as a noisy or broken one, stands out as a row of a different
  texture.
- A channel with an offset shows as a row of solid color, so offsets are easy to spot. Remove them
  before the WaveformScope, or with **Offset** where every channel has the same one.

The heatmap has its own range, separate from the traces' range, because it usually reads best at a
much smaller one. A smaller range raises the contrast, so that spikes reach the light end of the
colormap and smaller activity becomes visible.

The bar under **Color** also sets a threshold. Values between minus and plus the threshold are
drawn black, and only those beyond it keep their color. Drag the threshold up until it's just above
the noise, and the background goes black, leaving only the spikes, each a short mark in its
channel's row. This effectively turns the heatmap into a raster plot of the spiking on every
channel.

1. Check **Heatmap**, or press <kbd>H</kbd>.
1. Check **Fit**, or press <kbd>F</kbd>, to fit every channel into the plot.
1. In **Color**, which replaces **Range**, set the amplitude of the brightest color. Drag along its
   bar to set the threshold.

^^^
![64 channels as a heatmap](../../images/tutorials/view-ephys-data/waveform-heatmap.png)
^^^ 64 channels as a heatmap, fitted to the plot. Spikes on channels 26 to 34 show as bright marks. The number labels correspond to the steps described in the ordered list above.

The rows sit exactly where the traces do, so switching between the views keeps every channel in
place, and each view keeps its own range. To read one row's values, double-click it to expand it
as a trace, and double-click again to return to the heatmap.

### The timebase

The timebase, the time the plot spans, decides what you can see. At a few milliseconds, a spike
fills the plot, and you can see its shape. At around a second, you see the pattern of spikes, such
as bursts. At several seconds, you see slow rhythms, and how activity changes over time.

1. Press <kbd>Ctrl</kbd>+<kbd>D</kbd> to shorten the timebase, or choose a value from **Timebase**.
1. Press <kbd>Ctrl</kbd>+<kbd>A</kbd> to lengthen it, or <kbd>T</kbd> for the longest.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/waveform-timebase.mp4" type="video/mp4">
</video>
^^^ An expanded channel, with the timebase shortened from 1 s to 25 ms, lengthened once, then set to the longest, 10 s.

As the timebase gets shorter, the sweep gets faster, until it would be too fast to follow. So at
short timebases, where a sweep lasts 10 refreshes of the display or fewer (on a 60 Hz display,
0.1 s and shorter), the traces stop sweeping, and each frame shows the last whole sweep instead, as
on a triggered oscilloscope.

At the other end, the longest timebase is the length of the record. While paused, it shows
everything the record holds, which makes <kbd>T</kbd> a quick way to get an overview of the last
seconds before you paused: press <kbd>T</kbd>, find the event you're after, and right-drag a box
around it to zoom in. The WaveformScope in the video has a `HistorySize` of 74 MB, which holds about
10 s of its 64 channels.

### Range and row height

Two settings decide how large each waveform is drawn. **Range** is the amplitude each row spans,
like the volts per division of an oscilloscope: a smaller range magnifies the waveforms, so that
small spikes become visible, and a larger one fits large signals, such as slow field potentials or
artifacts, without them spilling over their neighbors. **Chan. Height** is how tall each row is
drawn, in pixels: taller rows spread the waveforms apart without magnifying them, and shorter ones
fit more channels on screen.

1. Set **Chan. Height** with **-** and **+**, or hold <kbd>Ctrl</kbd> and turn the wheel. Or check
   **Fit**, or press <kbd>F</kbd>, to fit every channel into the plot. **Fit** keeps them fitted as
   you resize the window, and changing the height by hand turns it off.
1. Choose the **Range**, or hold <kbd>Alt</kbd> and turn the wheel.

^^^
![64 channels with 40 px rows at a 250 µV range](../../images/tutorials/view-ephys-data/waveform-range.png)
^^^ A 250 µV range with 40 px rows. The number labels correspond to the steps described in the ordered list above.

The **Range** presets step 1, 2.5, 5, and 10 through the decades around the current range, so they
suit data of any size, whatever units **Scale** gives it.

### Measuring with cursors

Reading values off the plot by eye is imprecise. Cursors measure times and amplitudes on the
selected channel exactly, for questions such as:

- How far apart are two spikes? Place a cursor on each and read **dt**.
- What's the frequency of an oscillation? Place two cursors one cycle apart and read **1/dt**.
- How large is a spike against the noise? Place one cursor on its trough and one on the baseline,
  and read **dy**.
- Does a spike reach a neighboring channel at the same time? Expand the channel, then step through
  its neighbors with <kbd>Q</kbd> and <kbd>E</kbd>: the cursors stay at their times.

1. Press <kbd>Space</kbd>, or click **Pause**.
1. Press <kbd>C</kbd>, or check **Cursors**. They measure the selected channel: click its trace to
   select it.
1. Drag a cursor's line to move it. <kbd>←</kbd> and <kbd>→</kbd> step the active cursor one pixel
   column at a time.
1. Click **+ Add cursor**, or press <kbd>+</kbd>, to add a cursor (up to four).
1. Read each cursor's time and amplitude in the table, and its distance from the reference cursor,
   **C0**:
   - **dt**, the time difference, and **1/dt**, its frequency
   - **dy**, the amplitude difference

^^^
![Two cursors on neighboring spikes of an expanded channel](../../images/tutorials/view-ephys-data/waveform-cursors.png)
^^^ Two cursors on the troughs of neighboring spikes, 3.37 ms apart. The number labels correspond to the steps described in the ordered list above.

A WaveformScope doesn't know the units of its data, so it labels amplitudes in arbitrary units
(a.u.).

When the plot spans more samples than it has pixel columns, each column is drawn from several
samples, and a cursor reads their minimum and maximum. **dy** is then given as a range, which the
true difference lies within. To measure exactly, such as a spike's peak, zoom in until each sample
has its own pixel column, and step the cursor onto the peak sample with <kbd>←</kbd> and
<kbd>→</kbd>.

Click a cursor's time label to make it the reference. <kbd>Delete</kbd> removes the active cursor.
The **Home** button, beside **+ Add cursor**, brings the cursors back into view, keeping their
spacing. While paused, a cursor's button in the table centers the view on it.

### Clipping warnings

When a signal is larger than the input amplifier or ADC can handle, the amplifier saturates, and
the channel clips: its waveform runs flat along the limit of the range, and the signal beyond it is
lost for good. Spikes on a clipping channel are cut off, and among many channels, a clipping one is
easy to miss. So the WaveformScope warns you, and you can fix the cause, such as a poor reference, a
gain that is too high, or an analog input range too narrow for the signal, before you record.

1. Watch the channel labels. A label flashes red if its channel reached the limit in the last
   second.
1. When **CLIPPING** flashes in the plot's top right corner, click it to bring the first clipping
   channel into view, or, with a channel expanded, to expand it.
1. To silence the warnings, uncheck **Clipping**. To silence one channel that is always clipping,
   such as an unconnected one, hide it.

^^^
![The clipping warning](../../images/tutorials/view-ephys-data/waveform-clipping.png)
^^^ The clipping warning, paused, which holds the marks steady. This recording never clipped, so for this screenshot **SaturationLow** and **SaturationHigh** were set to −120 and 120 µV. The number labels correspond to the steps described in the ordered list above.

The last second is counted in data, not time on the clock, so the warnings stay while no data
arrives. While paused, they stay as they were when you paused and stop flashing, so the channels
that were clipping stay marked while you inspect them.

The WaveformScope finds the limits from its **SaturationLow** and **SaturationHigh** properties or,
when they are empty, from the range of the data's integer type. See
[Getting started](#getting-started-with-the-waveformscope).

### Colors and color groups

**Palette** sets the trace colors: the Open Ephys GUI's colors, Glasbey colors chosen to be easy to
tell apart, or one custom color for every trace.

Channels often belong together in fixed-size blocks, such as the four channels of a tetrode. Color
groups draw neighboring channels in a shared color, in blocks of a size you choose, so you can see
at a glance which channels belong together, even in a crowded plot. The groups take their colors
from a palette of their own, chosen to tell groups apart, whatever **Palette** is set to.

1. Check the box under **Color Groups**.
1. Set how many channels each group holds in the field beside it, or with **-** and **+**.

^^^
![64 channels drawn in groups of 4](../../images/tutorials/view-ephys-data/waveform-groups.png)
^^^ Channels drawn in groups of 4. The number labels correspond to the steps described in the ordered list above.
