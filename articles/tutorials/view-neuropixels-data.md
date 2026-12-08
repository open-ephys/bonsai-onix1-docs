---
uid: view-neuropixels-data
title: Viewing Neuropixels Data
---

^^^
![A NeuropixelsV2ProbeScope showing every channel as a heatmap, with the probe colored by spike rate](../../images/tutorials/view-neuropixels-data/hero.png)
^^^ A NeuropixelsV2ProbeScope showing the spike band of a recording from mouse hippocampus as a heatmap, with threshold crossings detected and each electrode on the probe colored by its channel's spike rate.

This tutorial shows how to watch Neuropixels data live with the `NeuropixelsV1ProbeScope` and
`NeuropixelsV2ProbeScope` visualizer nodes. A ProbeScope draws the probe beside its channels'
waveforms, so you can see where on the probe each signal comes from, and adds features to find,
filter, and group channels. The tutorial describes the ProbeScope's GUI, then explains how to use
its features to inspect the data.

The ProbeScopes are built on the viewer of the `WaveformScope`, which shows ephys and analog data
from any device, so the two share most of their controls. See
[Viewing Ephys and Analog Data](xref:view-ephys-data).

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

The screenshots show data from a recording of area CA1 of mouse hippocampus with a Neuropixels 2.0
quad-shank probe, from [DANDI:001470](https://dandiarchive.org/dandiset/001470/draft)
(Mohapatra, Leaman, Janssen, Baker, and van der Meer, CC BY 4.0).

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect a Neuropixels headstage to a port of the ONIX breakout board, and switch the port on.
- [Configure your probes](xref:neuropixels-configuration).

## Getting started with the ProbeScope

A ProbeScope shows the data of the node it follows, so it goes after the
<xref:OpenEphys.Onix1.NeuropixelsV1eData> or <xref:OpenEphys.Onix1.NeuropixelsV2eData> node. Unlike
a WaveformScope, it takes the whole data frame, and finds the probe's sample rate, gain, and channel
map from its headstage configuration node, so there's nothing to set up. Copy the workflow for your
hardware into the Bonsai editor with the clipboard icon at its top right.

<div class="side-by-side">
<div>

Neuropixels 1.0:

::: workflow
![Workflow that acquires from the probe of a NeuropixelsV1e headstage and shows it in a ProbeScope](../../workflows/tutorials/view-neuropixels-data/probe-scope-np1.bonsai)
:::

</div>
<div>

Neuropixels 2.0:

::: workflow
![Workflow that acquires from the first probe of a NeuropixelsV2e headstage and shows it in a ProbeScope](../../workflows/tutorials/view-neuropixels-data/probe-scope.bonsai)
:::

</div>
</div>

**DeviceName** and **HistorySeconds** can only be set in the Bonsai editor's property grid: the
ProbeScope's window has no controls for them. **DeviceName** names the device whose data is shown;
left empty, as in the workflows above, it's the device of the data node before the ProbeScope.
**HistorySeconds** sets how long the [record](#the-pause-button-and-record-bar) is.

[Start the workflow](xref:workflow-editor#starting-the-workflow), then double-click the ProbeScope
node to open its window. The window only opens while the workflow is running, and you can close
and reopen it at any time.

^^^
![The ProbeScope with its default settings, with its four areas outlined](../../images/tutorials/view-neuropixels-data/anatomy.png)
^^^ A ProbeScope with its default settings: the wideband signals at a 2.5 s timebase, ordered by depth with a lane for each shank, beside the probe pane. The number labels correspond to the list below.

The window has four areas:

1. [The probe pane](#the-probe-pane), which draws the probe and its enabled electrodes.
1. [The plot](#the-plot), where each channel's waveform is drawn in a row.
1. [The control panel](#the-control-panel), which sets what is drawn and how.
1. [The Pause button and record bar](#the-pause-button-and-record-bar): **Pause** pauses the
   display, and the bar below it shows how much of the record is filled.

Almost everything in the window can also be done from the keyboard and mouse. See
[Keys and mouse](#keys-and-mouse).

The screenshots show the `NeuropixelsV2ProbeScope`, but the `NeuropixelsV1ProbeScope`'s GUI is
very similar. Where the two differ substantially, a note says so.

### The probe pane

<div class="side-by-side wide-text narrow-image">
<div>

The probe pane draws the probe to scale, with its enabled electrodes, and links it to the plot:
hovering over an electrode highlights its channel's trace, and hovering over a trace highlights its
electrode. Clicking an electrode selects its channel, and double-clicking it expands the channel, so
you can go straight from a place on the probe to its signal.

1. **Default**, **Groups**, and **Rate**, at the top, set how the electrodes are colored: amber, by
   [group](#channel-groups), or by [spike rate](#spikes-and-spike-rates). The swatches below them
   select and edit the groups.
1. **Fit**, or <kbd>F</kbd> over the probe, fits the selected electrodes' channels to the plot.
1. **Ruler** adds a ruler, to measure distances on the probe.
1. The bottom of the pane gives the channel, electrode, shank, group, and spike rate of the
   electrode under the mouse cursor, or of the selected electrode.
1. The arrow in the top corner, or <kbd>P</kbd>, hides the pane, to give the plot more room.
   Dragging the gap beside it resizes it.

You move around the probe, select electrodes, and measure with rulers as in the configuration GUI's
[probe view](xref:neuropixels-configuration#the-probe-view), with the same mouse and keyboard
actions, though the ProbeScope can't change the probe's configuration.

</div>
<div>

^^^
![The probe pane with its parts numbered](../../images/tutorials/view-neuropixels-data/probe-pane.png)
^^^ The probe pane, widened by dragging the gap beside it, with channel 359 selected. The number labels correspond to the list beside it.

</div>
</div>

### The plot

The plot draws each channel's waveform in a row, against time. On a multi-shank probe, each shank
has a [lane](#shank-lanes) of its own. Around the waveforms, the plot shows where you are in the
data:

^^^
![The plot, with its parts numbered](../../images/tutorials/view-neuropixels-data/plot.png)
^^^ The plot, live, with channel 359 selected, channels 310 and 311 hidden, and the mouse cursor on channel 355. The number labels correspond to the list below.

1. **Channel labels** run down the left of each lane. The label of the channel under the mouse
   cursor is filled in its trace color, and the label of the selected channel, which the
   [cursors](#measuring-with-cursors) measure, is boxed. Hidden channels' labels are dimmed. When
   the rows are shorter than the labels, only every 2nd, 5th, or 10th channel is labeled.
1. **Time labels** run along the top. While live, they show the time since the start of the sweep.
   While paused, they show the time before the moment you paused.
1. **The sweep cursor**, a yellow line in each lane, marks where new samples are being drawn or,
   while paused, where the display stopped. While paused, the plot right of it, which shows the
   previous sweep, is darkened.
1. **Divisions**, dim grey dotted lines running down each lane, divide it into ten divisions of
   time. They're faint, so that they don't compete with the traces, and easiest to see where no
   trace is drawn, such as in the rows of hidden channels.
1. **The time scroll bar**, below the plot, shows where the view sits in the record. While paused,
   drag it to move through time.
1. **The readout**, in the lower right, gives the channel, time, and amplitude under the mouse
   cursor.
1. **The maximize button**, in the top right corner, or <kbd>M</kbd>, gives the plot the whole
   window. **CLIPPING** flashes beside it when a channel [clips](#clipping-warnings).

### The control panel

^^^
![The ProbeScope's control panel with numbered controls](../../images/tutorials/view-neuropixels-data/control-panel.png)
^^^ The ProbeScope's control panel. The number labels correspond to the list below.

1. **Band**, **CMR**, and **AC** set what is drawn. See [Bands and filters](#bands-and-filters).
   **Heatmap**, **Cursors**, **Clipping**, and **Groups** turn on [the heatmap](#the-heatmap),
   [the cursors](#measuring-with-cursors), [clipping warnings](#clipping-warnings), and
   [group colors](#channel-groups).
1. **Order** and **Shanks** set the order of the rows. See [Channel order](#channel-order) and
   [Shank lanes](#shank-lanes).
1. **Timebase (s)** sets the time the plot spans. See [The timebase](#the-timebase).
1. **Chan. Height (px)**, **Fit**, and **Range (uV)** set the row height and the amplitude each row
   spans (**Color** in the heatmap). See [Range and row height](#range-and-row-height).
1. **Palette** sets the trace colors: the Open Ephys GUI's colors, Glasbey colors chosen to be easy
   to tell apart, or one custom color.
1. **Threshold (uV)** detects threshold crossings. **...** sets the detection parameters, and
   **Clear** discards the collected waveforms. See
   [Spikes and spike rates](#spikes-and-spike-rates).
1. **Pause** pauses the display. The bar shows how full the
   [record](#the-pause-button-and-record-bar) is.

The arrow beside **Control Panel** collapses the panel. Number fields, such as **Timebase**,
**Range**, and **Threshold (uV)**, take effect when you leave the field, by pressing
<kbd>Enter</kbd> or clicking elsewhere.

### The Pause button and record bar

When the window opens, the waveforms start sweeping across the plot from left to right, as on an
oscilloscope, with each sweep drawing over the last. You'll also notice the bar under **Pause**
filling up, and **Record Length** counting the seconds beside it, out of the seconds the record can
hold.

^^^
![Pause, with the record bar and Record Length below it](../../images/tutorials/view-neuropixels-data/record.png)
^^^ The record filling: 6 s of the 10 s it holds.

The bar shows how full the record is. The record holds the samples the ProbeScope has received, not
just the picture on the screen, and it's what makes pausing useful. When you pause the display, you
don't get a frozen picture: the ProbeScope redraws the plot from the record, so you can scroll back
through the recent signals, and zoom in on them in full detail, even though they arrived before you
paused.

1. Press <kbd>Space</kbd>, or click **Pause**, to pause the display. Pausing only stops the
   display: the workflow keeps acquiring, and nodes after the ProbeScope, such as one that saves the
   data, keep receiving it.
1. Press <kbd>Space</kbd> again to resume.

While the display is paused, the record stops filling, so the signals you're inspecting don't
change. When you resume, the record clears and starts filling again. Once it is full, the oldest
samples are dropped as new ones arrive, so it always holds the most recent signals. The ProbeScope's
**HistorySeconds** property sets how long that is: 10 s by default, which for a Neuropixels probe
takes about 460 MB of memory.

### Keys and mouse

The ProbeScope is meant to be driven while you watch the data, with your left hand near
<kbd>W</kbd>, <kbd>A</kbd>, <kbd>S</kbd>, and <kbd>D</kbd> and your right hand on the mouse, so you
can pause on an event and zoom in on it in a few seconds.

^^^
![The keyboard, with the keys colored by what they act on](../../images/tutorials/view-neuropixels-data/keyboard.png)
^^^ The keys, colored by what they act on.

The keys and mouse follow one scheme:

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
| <kbd>F</kbd> | Fit every channel into the plot, or stop fitting; over the probe, fit the selected electrodes' channels |
| <kbd>H</kbd> | Switch between traces and the heatmap |
| <kbd>X</kbd>, <kbd>Q</kbd>, <kbd>E</kbd> | Expand or collapse the selected channel; select, or expand, the previous or next channel |
| <kbd>C</kbd> | Show or hide the cursors |
| <kbd>←</kbd>, <kbd>→</kbd> | Step the active cursor by a pixel column, or ten with <kbd>Shift</kbd> |
| <kbd>+</kbd>, <kbd>−</kbd> or <kbd>Delete</kbd> | Add a cursor, or remove the active one |
| <kbd>U</kbd> | Detect threshold crossings, or stop detecting them |
| <kbd>K</kbd> | Draw each shank in a lane of its own, or every shank in one lane |
| <kbd>L</kbd> | Widen the lane under the mouse cursor, or give the lanes equal widths |
| <kbd>G</kbd> | Draw the channels in their groups' colors, or not |
| <kbd>1</kbd> to <kbd>9</kbd> | Select a group's electrodes; pressed twice, fit its channels to the plot |
| <kbd>Ctrl</kbd>+<kbd>1</kbd> to <kbd>9</kbd>, <kbd>Shift</kbd>+<kbd>1</kbd> to <kbd>9</kbd> | Make the selected electrodes a group, or add them to it |
| <kbd>Delete</kbd> over the probe | Take the selected electrodes out of their groups |
| <kbd>P</kbd> | Hide or show the probe pane |
| <kbd>M</kbd> | Give the plot the whole window, or restore the layout |
| <kbd>Esc</kbd> | Clear the selection, or cancel a zoom box |

^^^
![A mouse, with the gestures of each button and the wheel](../../images/tutorials/view-neuropixels-data/mouse.png)
^^^ The gestures of each mouse button and the wheel over the plot.

| Mouse | Action |
| :--- | :--- |
| Right-drag | Zoom to the box dragged |
| Right double-click | Zoom all the way out |
| Middle-drag | Grab the plot and move it through the channels and, while paused, time |
| Double-click a channel or its electrode | Expand or collapse the channel |
| Click a trace or electrode | Select its channel, which the cursors measure |
| Click or drag along the channel labels | Show channels; with <kbd>Shift</kbd>, hide them |
| Drag a cursor's line | Move the cursor |
| Wheel or <kbd>Ctrl</kbd>+wheel on an expanded channel | Move along, or magnify, its amplitudes |

Keys are ignored while you type in a field. Over the probe pane, the mouse and keys move around the
probe and select electrodes as in the configuration GUI's
[probe view](xref:neuropixels-configuration#the-probe-view).

### Where settings are saved

Every control in the window is a property of the ProbeScope node, and the two are linked: a change
in the window shows in the property grid at once, and the other way around. There's no OK or
Cancel; changes apply as you make them. The ProbeScope never changes the probe's configuration,
which belongs to the headstage configuration node.

| What | Saved |
| :--- | :--- |
| The settings: the controls in the control panel, the probe pane's coloring, groups, hidden channels, and the properties in the property grid | With the workflow, as the ProbeScope node's properties, when you save the workflow in the Bonsai editor |
| The view: whether the display is paused, where it's scrolled and zoomed to, the expanded and selected channels, the widened lane, the cursors, the collected spike waveforms, and the record | Not saved |

## Using the ProbeScope

### Navigating the plot

With 384 channels, the plot is too crowded to read all at once: each channel gets too few pixels to
show a spike's shape, and the sweep writes over a moment before you can study it. Instead, scroll
to the channels of interest, enlarge them, and pause the display to hold a moment and look back
through it. The probe pane is a shortcut: click an electrode to bring its channel into view, or
select several and press <kbd>F</kbd> to fit their channels to the plot.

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
1. Middle-drag to grab the plot and move it through the channels and, while paused, through time,
   both at once.
1. Right-drag a box to zoom to it: the time it spans fills the plot's width, and the channels it
   touches fill its height. While live, a zoom box only zooms the channels, since the sweep moves
   under it. Right double-click to zoom all the way out.
1. Press <kbd>Space</kbd> again to resume.
1. Hide the channels you don't need, such as those on electrodes outside the brain, which only take
   up room: <kbd>Shift</kbd>+click their labels, or <kbd>Shift</kbd>+drag along several. Click or
   drag along the labels again to show them. Hidden channels stay hidden when you save the workflow,
   and don't raise [clipping warnings](#clipping-warnings).

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-neuropixels-data/navigate.mp4" type="video/mp4">
</video>
^^^ Navigating a ProbeScope's plot, in the order of the steps above, ending by hiding the top 12 channels of the first lane and showing channel 318 again.

Each pixel column of the plot is drawn from the minimum and maximum of the samples it covers, so a
brief spike stays visible even when the plot spans seconds. Zooming in spreads the samples over more
pixels, until each sample has a pixel of its own.

### The expanded channel

To study one channel closely, expand it: double-click its trace or its electrode, or select it and
press <kbd>X</kbd>. It then fills the whole plot, like the screen of an oscilloscope. Labels down
the left give the amplitude of each division, and its name in the top left gives the amplitude and
time per division, so you can read a spike's size and duration straight off the plot.

Within the range, you can magnify the expanded channel to look at small details, such as the shape
of a spike's trough. The wheel moves the view up and down its amplitudes,
<kbd>Ctrl</kbd>+wheel magnifies it about the mouse cursor, and a right-drag zooms to a box.

<kbd>Q</kbd> and <kbd>E</kbd> expand the previous or next channel in its place, keeping the time in
view. Neighboring electrodes on a Neuropixels probe are close enough to record the same neurons, so
this lets you follow one spike from channel to channel, and see how far along the probe it reaches
and how its shape changes. Double-click again, or press <kbd>X</kbd>, to collapse it and return to
the view from before.

With threshold crossings detected, the expanded channel's spike waveforms build up in an event pane
beside it. See [Spikes and spike rates](#spikes-and-spike-rates).

^^^
![An expanded channel in the spike band, with its event pane](../../images/tutorials/view-neuropixels-data/expanded.png)
^^^ Channel 215 expanded in the spike band, at 50 µV and 50 ms per division, with its 551 spike waveforms so far in the event pane.

### Channel order

The order of the rows decides what you can compare at a glance:

- **By depth** (the default), neighboring electrodes sit in neighboring rows, so a spike seen on
  several electrodes, or a rhythm that changes with depth, shows as one pattern. This is usually the
  order you want.
- **Physically**, each row also sits at its electrode's depth, so the plot is laid out to the
  probe's scale, like the probe pane beside it: stretches with no enabled electrodes show as gaps of
  their size, and electrodes at the same depth overlap. Use it to see how far apart activity really
  is along the probe.
- **By channel number**, the rows match the channels in the recorded data, which helps when you
  track down a channel by its number, such as one your spike sorter flagged.

1. Choose the order from **Order**: `Depth`, `Physical`, or `Channel`.
1. With the rows ordered by depth or physically, **Shanks** draws each shank of a multi-shank probe
   in a lane of its own. See [Shank lanes](#shank-lanes).

^^^
![The ProbeScope with its rows in channel order](../../images/tutorials/view-neuropixels-data/order.png)
^^^ The same signals in channel order, where **Shanks** doesn't apply and is grayed out. The number labels correspond to the steps described in the ordered list above.

### Shank lanes

On a multi-shank probe, such as a Neuropixels 2.0 quad-shank probe, each shank records from its
own column of tissue. With the rows ordered by depth or physically, the ProbeScope draws each shank
in a lane of its own, side by side, as in the screenshot in
[Getting started](#getting-started-with-the-probescope). The rows are level across the lanes, so
electrodes at the same depth on different shanks sit side by side, and you can compare what each
shank records at that depth, or follow a signal that spreads across shanks.

With several lanes, each is narrower, and its waveforms are harder to read. To look closely at one
shank, widen its lane, which shrinks the others to strips.

1. Click the button in the top corner of a lane, or press <kbd>L</kbd> over it, to widen it.
1. Click the button again, or press <kbd>L</kbd> again, to give the lanes equal widths.
1. Uncheck **Shanks**, or press <kbd>K</kbd>, to draw every shank in one lane. Electrodes at the
   same depth on different shanks then sit in neighboring rows.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-neuropixels-data/lanes.mp4" type="video/mp4">
</video>
^^^ Widening and restoring a shank's lane, then turning **Shanks** off and on, in the order of the steps above.

**Shanks** is saved with the workflow, but the widened lane isn't.

### Bands and filters

Each channel records a mix of signals: the slow field potentials of the tissue around it, the
spikes of nearby neurons, and noise, some of which every channel picks up. The band and filters
pick out the part you want to look at:

- `Wideband` shows everything the probe records. Use it to check the overall health of the
  recording, as large artifacts and noise show here first.
- `Spike` is high-pass filtered from 300 Hz, which removes the field potentials, so that spikes sit
  on a flat baseline. Use it to see spikes and to [detect them](#spikes-and-spike-rates). On a
  Neuropixels 1.0 probe with its spike filter on, the `AP` band takes its place.
- `LFP` is low-pass filtered to 500 Hz, for field potentials and oscillations, such as the theta
  rhythm of the hippocampus. It's best viewed at a long [timebase](#the-timebase), and in
  [the heatmap](#the-heatmap), which shows how it changes with depth.
- **AC** removes each channel's offset with a 1 Hz high-pass filter. Each channel of the wideband
  and LFP signals has an offset of its own, which pushes its trace away from the middle of its row,
  and shows as solid color in the heatmap. The `Spike` and `AP` bands have no offsets, so **AC** is
  disabled for them.
- **CMR** (common median reference) removes noise that reaches many channels at once, such as
  electrical interference. It subtracts from each channel, at each sample, the median of the
  channels that share its ADC, which leaves the activity that is local to each electrode.

1. Leave **AC** checked.
1. Check **CMR** to remove shared noise.
1. Choose the band from **Band**.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-neuropixels-data/filters.mp4" type="video/mp4">
</video>
^^^ The wideband signals with **AC** turned on, then **CMR**, then the `Spike` and `LFP` bands.

The bands differ between the `NeuropixelsV1ProbeScope` and the `NeuropixelsV2ProbeScope`, as
Neuropixels 1.0 probes record their own AP and LFP bands:

| Band | Neuropixels 2.0 | Neuropixels 1.0 |
| :--- | :--- | :--- |
| `Wideband` | 0.5 Hz to 10 kHz, 30 kHz | 0.2 Hz to 10 kHz, 30 kHz, only with the probe's 300 Hz spike filter off |
| `AP` | Not offered | 300 Hz to 10 kHz, 30 kHz, as the probe records it, only with the probe's 300 Hz spike filter on |
| `Spike` | 300 Hz to 6 kHz, 30 kHz | 300 Hz to 6 kHz, 30 kHz, filtered from `Wideband`, only with the probe's 300 Hz spike filter off |
| `LFP` | 0.5 Hz to 500 Hz, 2.5 kHz | 0.2 Hz to 500 Hz, 2.5 kHz |

Neuropixels 2.0 probes record wideband signals, and the ProbeScope filters the other bands from
them. Neuropixels 1.0 probes record their own AP and LFP bands. With the probe's spike filter off,
its AP band is wideband instead, and the ProbeScope filters the `Spike` band from it. All bands are
in microvolts.

The band and filters only change what is drawn, not the data passed on to the rest of the
workflow, and they can't be changed while the display is paused.

### The heatmap

A stack of traces shows each channel's waveform, but makes it hard to see patterns that span many
channels at once. The heatmap draws each channel as a row of color instead of a trace. Values near
zero are black. Negative values are drawn in blues and positive ones in reds, brighter the larger
they are, until at the ends of the range they fade to light blue and light yellow, which look nearly
white. Spikes are negative, so large spikes show as light blue to white marks. All 384 channels
fit on screen at once, where traces would be unreadable, and with the rows ordered by depth, the
heatmap becomes a picture of activity along the probe:

- A spike seen on several neighboring electrodes shows as one bright mark spanning their rows, so
  you can see how far along the probe a unit reaches.
- Stretches of the probe with many active units show as bands of frequent marks, and quiet
  stretches as dark ones.
- In the `LFP` band, field potentials that travel across the probe's depth show as bands that slant
  across the rows.
- A channel unlike its neighbors, such as a noisy one, stands out as a row of a different texture.
  A channel with an offset shows as a row of solid color, so leave **AC** checked.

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
![The spike band as a heatmap](../../images/tutorials/view-neuropixels-data/heatmap.png)
^^^ The spike band as a heatmap, with every channel fitted to the plot. Bursts of spikes on channels 210 to 218 show as bright marks. The number labels correspond to the steps described in the ordered list above.

^^^
![The spike band heatmap with its threshold above the noise](../../images/tutorials/view-neuropixels-data/heatmap-raster.png)
^^^ The same heatmap with its threshold raised to 50 µV, just above the noise, so that only the spikes keep their color.

The rows sit exactly where the traces do, so switching between the views keeps every channel in
place, and each view keeps its own range. To read one row's values, double-click it to expand it
as a trace, and double-click again to return to the heatmap.

### The timebase

The timebase, the time the plot spans, decides what you can see. At a few milliseconds, a spike
fills the plot, and you can see its shape. At around a second, you see the pattern of spikes, such
as bursts. At several seconds, you see slow rhythms in the `LFP` band, and how activity changes over
time.

1. Press <kbd>Ctrl</kbd>+<kbd>D</kbd> to shorten the timebase, or choose a value from **Timebase**.
1. Press <kbd>Ctrl</kbd>+<kbd>A</kbd> to lengthen it, or <kbd>T</kbd> for the longest.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-neuropixels-data/timebase.mp4" type="video/mp4">
</video>
^^^ An expanded channel, with the timebase shortened from 1 s to 25 ms, lengthened once, then set to the longest, 10 s.

As the timebase gets shorter, the sweep gets faster, until it would be too fast to follow. So at
short timebases, where a sweep lasts 10 refreshes of the display or fewer (on a 60 Hz display,
0.1 s and shorter), the traces stop sweeping, and each frame shows the last whole sweep instead, as
on a triggered oscilloscope.

At the other end, the longest timebase is the longest **Timebase** value that fits in the record,
which with the default **HistorySeconds** of 10 s is the whole record. While paused, it shows
everything the record holds, which makes <kbd>T</kbd> a quick way to get an overview of the last
seconds before you paused: press <kbd>T</kbd>, find the event you're after, and right-drag a box
around it to zoom in.

### Range and row height

**Range** and **Chan. Height** decide how tall each waveform is drawn, as **Timebase** decides how
wide. **Range** is the amplitude each row spans, like the volts per division of an oscilloscope: a
smaller range magnifies the waveforms, so that small spikes become visible, and a larger one fits
large signals, such as field potentials or artifacts, without them spilling over their neighbors.
**Chan. Height** is how tall each row is drawn, in pixels. Since a row always spans the range,
taller rows magnify the waveforms too, but take up more of the screen, and shorter ones fit more
channels on screen. To magnify the waveforms while keeping as many channels on screen, lower the
range instead.

1. Set **Chan. Height** with **-** and **+**, or hold <kbd>Ctrl</kbd> and turn the wheel. Or check
   **Fit**, or press <kbd>F</kbd>, to fit every channel into the plot. **Fit** keeps them fitted as
   you resize the window, and changing the height by hand turns it off.
1. Choose the **Range**, or hold <kbd>Alt</kbd> and turn the wheel.

^^^
![The spike band with 40 px rows at a 250 µV range](../../images/tutorials/view-neuropixels-data/range.png)
^^^ The spike band at a 250 µV range with 40 px rows. The number labels correspond to the steps described in the ordered list above.

### Spikes and spike rates

Before you record, check that your electrodes pick up spikes, and where on the probe they
do. The ProbeScope detects spikes as threshold crossings on every channel, in the band shown.
On one channel, the waveforms of its spikes build up on top of each other in the event pane, so you
can see whether they have a consistent shape, as a unit's do, and set a threshold that catches them
but not the noise. Across the whole probe, the probe pane can color each electrode by its channel's
spike rate, which shows where the activity is, much as the
[electrode survey](xref:neuropixels-configuration#surveying-the-electrodes) does, but live and for
the electrodes you're recording from. Like the survey, the ProbeScope counts threshold crossings,
not sorted units.

1. Choose `Spike` from **Band**, or `AP` on a Neuropixels 1.0 probe with its spike filter on.
1. Click an electrode on the probe to select its channel. The bottom of the probe pane names the
   channel, electrode, and shank.
1. Double-click the electrode, or the channel's trace, to expand the channel.
1. Press <kbd>U</kbd>, or check the box under **Threshold (uV)**, to detect threshold crossings.
   The channel's waveforms build up in the event pane beside it.
1. Choose **Rate** above the probe to color each electrode by its channel's spike rate.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-neuropixels-data/probe.mp4" type="video/mp4">
</video>
^^^ Inspecting spikes, in the order of the steps above.

Set the threshold in the field beside its box, or drag the dashed line in the event pane. A new
threshold starts the collected waveforms and rates over. Choosing **Rate** turns on detection if
it's off. The **...** button sets each waveform's window (2 ms) and pre-trigger time (0.5 ms), and
the time constant the spike rate is averaged over (1 s). **Clear** discards the collected
waveforms. With **Rate** chosen, set the brightest rate in the field beside the color scale, and
drag the handle on the scale to set the darkest.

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
![Two cursors on neighboring spikes of an expanded channel](../../images/tutorials/view-neuropixels-data/cursors.png)
^^^ Two cursors on the troughs of neighboring spikes, 4.77 ms apart. The number labels correspond to the steps described in the ordered list above.

When the plot spans more samples than it has pixel columns, each column is drawn from several
samples, and a cursor reads their minimum and maximum. **dy** is then given as a range, which the
true difference lies within. To measure exactly, such as a spike's peak, zoom in until each sample
has its own pixel column, and step the cursor onto the peak sample with <kbd>←</kbd> and
<kbd>→</kbd>.

Click a cursor's time label to make it the reference. <kbd>Delete</kbd> removes the active cursor.
The **Home** button, beside **+ Add cursor**, brings the cursors back into view, keeping their
spacing. While paused, a cursor's button in the table centers the view on it.

### Clipping warnings

When a signal is larger than the probe's input amplifier or ADC can handle, the amplifier
saturates, and the channel clips: its waveform runs flat along the limit of the range, and the
signal beyond it is lost for good. Spikes on a clipping channel are cut off, and among 384 channels,
a clipping one is easy to miss. So the ProbeScope warns you, and you can fix the cause, such as a
poor reference or, on a Neuropixels 1.0 probe, a gain that is too high, before you record.

1. Watch the channel labels. A label flashes red if its channel reached the limit in the last
   second.
1. When **CLIPPING** flashes in the plot's top right corner, click it to bring the first clipping
   channel into view, or, with a channel expanded, to expand it.
1. To silence the warnings, uncheck **Clipping**. To silence one channel that is always clipping, hide it.

^^^
![The clipping warning](../../images/tutorials/view-neuropixels-data/clipping.png)
^^^ The clipping warning, paused, which holds the marks steady. This recording never clipped, so for this screenshot the clipping limit was lowered below its largest values. The number labels correspond to the steps described in the ordered list above.

The last second is counted in data, not time on the clock, so the warnings stay while no data
arrives. While paused, they stay as they were when you paused and stop flashing, so the channels
that were clipping stay marked while you inspect them.

> [!NOTE]
> On a Neuropixels 1.0 probe, the AP and LFP bands come from separate amplifiers with their own
> gains, which clip separately. The warnings apply to the band shown, so check both bands.

### Channel groups

When you find channels of interest, such as those around one unit, or the electrodes in one brain
region, you'll want to keep track of them. Groups mark channels you choose in a color of their own,
on both the traces and the probe, so you can pick them out in a crowded plot and come back to them
with one keypress. Up to nine groups are saved with the workflow, so they're there the next time
you run it.

1. Drag a box over electrodes on the probe to select them.
1. Press <kbd>Ctrl</kbd>+<kbd>1</kbd>, or <kbd>Ctrl</kbd>+click the **1** swatch, to make them
   group 1. <kbd>Shift</kbd> adds them to the group instead.
1. Check **Groups**, or choose **Groups** above the probe, or press <kbd>G</kbd>, to draw each
   grouped channel in its group's color, and the others gray.

^^^
![Channels in groups 1 to 4](../../images/tutorials/view-neuropixels-data/groups.png)
^^^ Four groups, drawn in their colors on the traces and the probe. The number labels correspond to the steps described in the ordered list above.

Press a group's number, or click its swatch, to select its electrodes, and press it twice to fit its
channels to the plot. <kbd>Delete</kbd> over the probe takes the selected electrodes out of their
groups.
