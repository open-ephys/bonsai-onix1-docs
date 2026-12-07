---
uid: view-ephys-data
title: Viewing Ephys and Analog Data
---

^^^
![A NeuropixelsV2ProbeScope showing every channel as a heatmap, with the probe colored by spike rate](../../images/tutorials/view-ephys-data/hero.png)
^^^ A NeuropixelsV2ProbeScope showing the spike band of a recording from mouse hippocampus as a heatmap, with threshold crossings detected and each electrode on the probe colored by its channel's spike rate.

This tutorial shows how to watch ephys and analog data live with two kinds of visualizer node:

- The `WaveformScope` draws each channel's waveform, whatever device the data comes from. It
  accepts a matrix of samples, such as the `AmplifierData` member of a data frame.
- The `NeuropixelsV1ProbeScope` and `NeuropixelsV2ProbeScope` are specific to Neuropixels probes.
  They accept whole data frames from a <xref:OpenEphys.Onix1.NeuropixelsV1eData> or
  <xref:OpenEphys.Onix1.NeuropixelsV2eData> node, draw the probe beside its channels' waveforms,
  and add features to find, filter, and group channels.

The ProbeScopes are built on the WaveformScope's viewer, so the two work the same way. Where they
look different, a section has a tab for each: select **ProbeScope** or **WaveformScope**. Sections
that only apply to the ProbeScopes say so. The tutorial starts with the features you'll use most
and moves on to more specialized ones.

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

The screenshots show data from a recording of area CA1 of mouse hippocampus with a Neuropixels 2.0
quad-shank probe, from [DANDI:001470](https://dandiarchive.org/dandiset/001470/draft)
(Mohapatra, Leaman, Janssen, Baker, and van der Meer, CC BY 4.0).

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the hardware that produces your data, such as a headstage on a port of the ONIX breakout
  board, and switch the port on.

## Set up the workflow

A visualizer node shows the data of the node it follows, so it goes after the node that produces
the data. Copy the workflow for your data into the Bonsai editor with the clipboard icon at its top
right.

# [ProbeScope](#tab/probescope)

Choose the workflow for your hardware:

<div class="side-by-side">
<div>

Neuropixels 1.0:

::: workflow
![Workflow that acquires from the probe of a NeuropixelsV1e headstage and shows it in a ProbeScope](../../workflows/tutorials/view-ephys-data/probe-scope-np1.bonsai)
:::

</div>
<div>

Neuropixels 2.0:

::: workflow
![Workflow that acquires from the first probe of a NeuropixelsV2e headstage and shows it in a ProbeScope](../../workflows/tutorials/view-ephys-data/probe-scope.bonsai)
:::

</div>
</div>

You must [configure your probe(s)](xref:neuropixels-configuration) before starting the workflow.

The ProbeScope screenshots show the `NeuropixelsV2ProbeScope`, but the `NeuropixelsV1ProbeScope`'s
GUI is very similar. Where the two differ substantially, a note says so.

# [WaveformScope](#tab/waveformscope)

This workflow shows the amplifier data of a headstage-64's RHD2164:

::: workflow
![Workflow that acquires from the RHD2164 of a headstage-64 and shows it in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope.bonsai)
:::

A WaveformScope accepts single-channel [Mats](xref:OpenCV.Net.Mat) of any depth, with a row for
each channel and a column for each sample, such as the `AmplifierData` member of the data frames
from an <xref:OpenEphys.Onix1.Rhd2164Data> or <xref:OpenEphys.Onix1.Rhs2116Data> node, or the
`AnalogData` member of the data frames from an <xref:OpenEphys.Onix1.AnalogInput> node. It doesn't accept a whole
[ONIX data frame](xref:data-elements), so
[select the member](xref:visualize-data#select-data-members) that holds the data, as in the
workflow above.

A WaveformScope has no prior knowledge of the device that produces the data, so it can't know the
data's sample rate, units, or limits. You must fill these in yourself, in its properties in the
Bonsai editor's property grid:

<div class="side-by-side wide-text">
<div>

1. **SampleRate**, **Scale**, and **Offset**. **SampleRate** is the data's sample rate.
   **Scale** and **Offset** convert each sample into the units drawn:
   (sample − **Offset**) × **Scale**. For the RHD2164, an **Offset** of 32768 and a **Scale** of
   0.195 give microvolts.
1. **SaturationLow** and **SaturationHigh**, the sample values at which a channel clips. Leave them
   empty for integer data that fills its type, such as the RHD2164's. Set them for floating-point
   data, or for an ADC that doesn't fill its integer type.
1. **HistorySize**, the memory, in megabytes, kept for scrolling back through the signal while
   paused.
1. **ColorGroupingEnabled** and **ColorGrouping**, which draw neighboring channels in a shared
   color, in groups of a fixed size.

The rest of the WaveformScope's properties can be edited in its GUI, and are discussed throughout
the tutorial. The WaveformScope screenshots show a WaveformScope with 64 channels of the
recording, converted to microvolts and high-pass filtered at 300 Hz.

</div>
<div>

^^^
![The properties of a WaveformScope set up for the RHD2164](../../images/tutorials/view-ephys-data/waveform-scope-properties.png)
^^^ The properties of the WaveformScope in the workflow above. The number labels correspond to the list beside it.

</div>
</div>

---

## Inspect the signals

### Open the viewer

[Start the workflow](xref:workflow-editor#starting-the-workflow), then double-click the visualizer
node.

Data starts accumulating in the record, which holds the data you can view after pausing the
display. Once the record is full, the oldest data is dropped as the newest is added. The record
clears and starts accumulating again when you resume the display after pausing. The bar under
**Pause** shows how full the record is, and **Record Length** shows how many seconds of data it
holds, out of its capacity.

# [ProbeScope](#tab/probescope)

^^^
![The ProbeScope with its default settings](../../images/tutorials/view-ephys-data/open.png)
^^^ A ProbeScope with its default settings: the wideband signal at a 2.5 s timebase, ordered by depth with a lane for each shank, beside the probe pane.

A ProbeScope's record holds a fixed amount of time, which its `HistorySeconds` property sets
(10 s by default). Ten seconds of data from a Neuropixels probe takes about 460 MB of memory.

# [WaveformScope](#tab/waveformscope)

^^^
![The WaveformScope showing 64 channels of high-pass filtered data](../../images/tutorials/view-ephys-data/waveform-scope-plain.png)
^^^ A WaveformScope at a 1 s timebase and a 250 µV range, with every channel fitted to the plot.

A WaveformScope's record holds a fixed amount of data, which its `HistorySize` property sets in
megabytes (512 MB by default). How many seconds that holds depends on the number of channels and
the sample rate: 64 channels at 30 kHz fill 512 MB in about 70 s.

---

Every setting is a property of the node, and is saved when you save the workflow.

### Order the channels

> [!NOTE]
> This section doesn't apply to the WaveformScope, which draws the channels in the order of the
> rows of its data.

The order of the rows decides what you can compare at a glance. When the rows are ordered by depth
(the default), neighboring electrodes sit in neighboring rows, so a spike seen on several electrodes, or a rhythm
that changes with depth, shows as one pattern. Ordered physically, each row also sits at its
electrode's depth, so the plot is laid out to the probe's scale: stretches with no enabled
electrodes show as gaps of their size, and electrodes at the same depth overlap. Ordered by channel
number, the rows match the channels in the recorded data, which helps when you track down a channel
by its number.

1. Choose the order from **Order**: `Depth`, `Physical`, or `Channel`.
1. On a multi-shank probe ordered by depth or physically, check **Shanks** (<kbd>K</kbd>) to draw
   each shank in a lane of its own. To widen a lane, click the button in its top corner, or press
   <kbd>L</kbd>.

^^^
![The ProbeScope with its rows in channel order](../../images/tutorials/view-ephys-data/order.png)
^^^ The same signal in channel order, where **Shanks** doesn't apply. The number labels correspond to the steps described in the ordered list above.

### Navigate the plot

Hundreds of channels can be difficult to parse simultaneously. They crowd the plot, each gets too
few pixels to show a spike's shape, and the sweep writes over a moment before you can study it.
Navigate the plot to inspect particular channels of interest: scroll and zoom to them, and pause to
hold a moment.

1. Turn the mouse wheel over the plot to scroll through the channels.
1. Hold <kbd>Ctrl</kbd> and turn the wheel to make the rows taller or shorter.
1. Hold <kbd>Alt</kbd> and turn the wheel to set the range, the amplitude each row spans.
1. Press <kbd>Space</kbd> to pause the display. Recording isn't affected.
1. Hold <kbd>Shift</kbd> and turn the wheel, or press <kbd>A</kbd> and <kbd>D</kbd>, to move back
   and forward in time.
1. Right-drag a box to zoom to it. Right double-click to zoom all the way out.
1. Press <kbd>Space</kbd> again to resume.

# [ProbeScope](#tab/probescope)

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/navigate.mp4" type="video/mp4">
</video>
^^^ Navigating a ProbeScope's plot, in the order of the steps above.

# [WaveformScope](#tab/waveformscope)

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/waveform-navigate.mp4" type="video/mp4">
</video>
^^^ Navigating a WaveformScope's plot, in the order of the steps above.

---

For every key and gesture, see the [Reference](#reference).

### Show the heatmap

If you do want to see every channel simultaneously, the heatmap can facilitate this: it draws each
channel as a row of color instead of a trace. Negative values are blue and positive ones red to
yellow, brighter the larger they are, fading to black near zero. This makes activity across
neighboring channels easier to see.

1. Check **Heatmap**, or press <kbd>H</kbd>.
1. Check **Fit**, or press <kbd>F</kbd>, to fit every channel into the plot.
1. In **Color**, which replaces **Range**, set the amplitude of the brightest color. Drag along its
   bar to draw smaller values black.

# [ProbeScope](#tab/probescope)

^^^
![The spike band as a heatmap](../../images/tutorials/view-ephys-data/heatmap.png)
^^^ The spike band as a heatmap, with every channel fitted to the plot. Bursts of spikes on channels 210 to 218 show as bright marks. The number labels correspond to the steps described in the ordered list above.

# [WaveformScope](#tab/waveformscope)

^^^
![64 channels as a heatmap](../../images/tutorials/view-ephys-data/waveform-heatmap.png)
^^^ 64 channels as a heatmap, fitted to the plot. Spikes on channels 26 to 34 show as bright marks. The number labels correspond to the steps described in the ordered list above.

---

### Inspect spikes

> [!NOTE]
> This section doesn't apply to the WaveformScope, as it depends on detecting threshold crossings,
> which only the ProbeScopes do.

Check that your electrodes pick up spikes. One channel's spike shapes can show whether it records a
unit, and help you set a threshold for detecting them. With **Rate** chosen, the probe then shows
the spike rate of every electrode. Like the
[electrode survey](xref:neuropixels-configuration#surveying-the-electrodes), the ProbeScope counts
threshold crossings, not sorted units.

1. Choose `Spike` from **Band**, or `AP` on a Neuropixels 1.0 probe with its spike filter on.
1. Click an electrode on the probe to select its channel. The bottom of the probe pane names the
   channel, electrode, and shank.
1. Double-click the electrode, or the channel's trace, to expand the channel.
1. Press <kbd>U</kbd>, or check the box under **Threshold (uV)**, to detect threshold crossings.
   The channel's waveforms build up in the event pane beside it.
1. Choose **Rate** above the probe to color each electrode by its channel's spike rate.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/probe.mp4" type="video/mp4">
</video>
^^^ Inspecting spikes, in the order of the steps above.

Set the threshold in the field beside its box, or drag the dashed line in the event pane. Choosing
**Rate** turns on detection if it's off. The **...** button sets each waveform's window (2 ms) and
pre-trigger time (0.5 ms), and the time constant the spike rate is averaged over (1 s). **Clear**
discards the collected waveforms. With **Rate** chosen, set the brightest rate in the field beside
the color scale, and drag the handle on the scale to set the darkest.

### Change the timebase

**Timebase (s)** sets the time one sweep spans. A short timebase spreads a few milliseconds across
the plot, so you can see the shape of each spike. A long one fits seconds of signal, so you can see
slow rhythms.

1. Press <kbd>Ctrl</kbd>+<kbd>D</kbd> to shorten the timebase, or choose a value from **Timebase**.
1. Press <kbd>Ctrl</kbd>+<kbd>A</kbd> to lengthen it, or <kbd>T</kbd> for the longest.

To watch one channel closely, as in the videos, double-click its trace to expand it, and
double-click again to collapse it.

At short timebases, where a sweep lasts 10 refreshes of the display or fewer (on a 60 Hz display,
0.1 s and shorter), each frame shows the last whole sweep, as on a triggered oscilloscope. The
longest timebase is the length of the record and, while paused, the span of data in the record.

# [ProbeScope](#tab/probescope)

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/timebase.mp4" type="video/mp4">
</video>
^^^ An expanded channel, with the timebase shortened from 1 s to 25 ms, lengthened once, then set to the longest, 10 s.

# [WaveformScope](#tab/waveformscope)

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/waveform-timebase.mp4" type="video/mp4">
</video>
^^^ An expanded channel, with the timebase shortened from 1 s to 25 ms, lengthened once, then set to the longest, 10 s.

The WaveformScope in the video has a `HistorySize` of 74 MB, which holds about 10 s of its 64
channels.

---

### Measure with cursors

Reading values off the plot by eye is imprecise. Cursors measure times and amplitudes exactly, such
as the interval between two spikes, or a spike's height against the noise.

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

# [ProbeScope](#tab/probescope)

^^^
![Two cursors on neighboring spikes of an expanded channel](../../images/tutorials/view-ephys-data/cursors.png)
^^^ Two cursors on the troughs of neighboring spikes, 4.77 ms apart. The number labels correspond to the steps described in the ordered list above.

# [WaveformScope](#tab/waveformscope)

^^^
![Two cursors on neighboring spikes of an expanded channel](../../images/tutorials/view-ephys-data/waveform-cursors.png)
^^^ Two cursors on the troughs of neighboring spikes, 3.37 ms apart. The number labels correspond to the steps described in the ordered list above.

A WaveformScope doesn't know the units of its data, so it labels amplitudes in arbitrary units
(a.u.).

---

Click a cursor's time label to make it the reference. <kbd>Delete</kbd> removes the active cursor.
The **Home** button, beside **+ Add cursor**, brings the cursors back into view, keeping their
spacing. While paused, a cursor's button in the table centers the view on it. Where a pixel column holds several samples, a cursor reads their minimum and
maximum, so **dy** is given as a range.

### Watch for clipping

A clipping channel has hit the limit of its range, and the signal beyond it is lost for good.
Watch for it so you can fix the cause, such as a poor reference or, on a Neuropixels 1.0 probe, an
excessive gain, before you record.

1. Watch the channel labels. A label flashes red if its channel reached the limit in the last
   second.
1. When **CLIPPING** flashes in the plot's top right corner, click it to bring the first clipping
   channel into view.
1. To silence the warnings, uncheck **Clipping**. Hidden channels don't raise warnings.

# [ProbeScope](#tab/probescope)

^^^
![The clipping warning](../../images/tutorials/view-ephys-data/clipping.png)
^^^ The clipping warning, paused, which holds the marks steady. This recording never clipped, so for this screenshot the clipping limit was lowered below its largest values. The number labels correspond to the steps described in the ordered list above.

# [WaveformScope](#tab/waveformscope)

^^^
![The clipping warning](../../images/tutorials/view-ephys-data/waveform-clipping.png)
^^^ The clipping warning, paused, which holds the marks steady. This recording never clipped, so for this screenshot **SaturationLow** and **SaturationHigh** were set to −120 and 120 µV. The number labels correspond to the steps described in the ordered list above.

A WaveformScope finds the limits from its **SaturationLow** and **SaturationHigh** properties or,
when they are empty, from the range of the data's integer type. See
[Set up the workflow](#set-up-the-workflow).

---

### Filter the signal

> [!NOTE]
> This section doesn't apply to the WaveformScope, which draws its data as it receives it. To filter
> it, place a filter node, such as a <xref:Bonsai.Dsp.Butterworth>, before the WaveformScope.

The raw signal mixes slow field potentials, spikes, and noise. Filters pick out the part you want to
look at, and remove noise the channels share.

1. Leave **AC** checked to remove each channel's offset with a 1 Hz high-pass filter.
1. Check **CMR** (common median reference) to subtract from each channel the median of the channels
   that share its ADC, which removes noise they have in common.
1. Choose the signal from **Band**: `Wideband`, `Spike`, or `LFP`. On a Neuropixels 1.0 probe with
   its spike filter on, the choices are `AP` and `LFP`.

> [!NOTE]
> The bands differ between the `NeuropixelsV1ProbeScope` and the `NeuropixelsV2ProbeScope`, as
> Neuropixels 1.0 probes record their own AP and LFP bands. See [Bands](#bands).

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/view-ephys-data/filters.mp4" type="video/mp4">
</video>
^^^ The wideband signal with **AC** turned on, then **CMR**, then the `Spike` and `LFP` bands.

These filters only change what is drawn, and can't be changed while the display is paused.

### Set the range and row height

Small spikes are hard to see at a wide range, and large signals spill over their neighbors at a
narrow one. **Range** is the amplitude each row spans, so a smaller range magnifies the traces.
**Chan. Height** is how tall each row is drawn, in pixels, so taller rows spread the traces apart
without magnifying them, and shorter ones fit more channels on screen.

1. Set **Chan. Height** with **-** and **+**, or hold <kbd>Ctrl</kbd> and turn the wheel. Or check
   **Fit**, or press <kbd>F</kbd>, to fit every channel into the plot. Changing the height by hand
   turns **Fit** off.
1. Choose the **Range**, or hold <kbd>Alt</kbd> and turn the wheel.

# [ProbeScope](#tab/probescope)

^^^
![The spike band with 40 px rows at a 250 µV range](../../images/tutorials/view-ephys-data/range.png)
^^^ The spike band at a 250 µV range with 40 px rows. The number labels correspond to the steps described in the ordered list above.

# [WaveformScope](#tab/waveformscope)

^^^
![64 channels with 40 px rows at a 250 µV range](../../images/tutorials/view-ephys-data/waveform-range.png)
^^^ A 250 µV range with 40 px rows. The number labels correspond to the steps described in the ordered list above.

---

### Group channels

Groups mark channels that belong together, so you can pick them out in a crowded plot.

# [ProbeScope](#tab/probescope)

A ProbeScope's groups are channels you choose, such as those near one unit, and you can come back to
them with one keypress. They're saved with the workflow.

1. Drag a box over electrodes on the probe to select them.
1. Press <kbd>Ctrl</kbd>+<kbd>1</kbd>, or <kbd>Ctrl</kbd>+click the **1** swatch, to make them group 1.
   <kbd>Shift</kbd> adds them to the group instead.
1. Check **Groups**, or choose **Groups** above the probe, or press <kbd>G</kbd>, to draw each
   grouped channel in its group's color, and the others gray.

^^^
![Channels in groups 1 to 4](../../images/tutorials/view-ephys-data/groups.png)
^^^ Four groups, drawn in their colors on the traces and the probe. The number labels correspond to the steps described in the ordered list above.

Press a group's number, or click its swatch, to select its electrodes, and press it twice to fit its
channels to the plot. <kbd>Delete</kbd> over the probe takes the selected electrodes out of their
groups.

# [WaveformScope](#tab/waveformscope)

A WaveformScope's groups are neighboring channels, in blocks of a fixed size, each drawn in a shared
color.

1. Check the box under **Color Groups**.
1. Set how many channels each group holds in the field beside it, or with **-** and **+**.

^^^
![64 channels drawn in groups of 4](../../images/tutorials/view-ephys-data/waveform-groups.png)
^^^ Channels drawn in groups of 4. The number labels correspond to the steps described in the ordered list above.

These settings are the WaveformScope's `ColorGroupingEnabled` and `ColorGrouping` properties, and
are saved with the workflow.

---

## Reference

### Control panel

# [ProbeScope](#tab/probescope)

^^^
![The ProbeScope's control panel with numbered controls](../../images/tutorials/view-ephys-data/control-panel.png)
^^^ The ProbeScope's control panel. The number labels correspond to the list below.

1. **Band**, **CMR**, and **AC** set the signal drawn (see [Bands](#bands)). **Heatmap**,
   **Cursors**, **Clipping**, and **Groups** turn those features on.
1. **Order** and **Shanks** set the order of the rows.
1. **Timebase (s)** sets the time one sweep spans.
1. **Chan. Height (px)**, **Fit**, and **Range (uV)** set the row height and the amplitude each row
   spans (**Color** in the heatmap).
1. **Palette** sets the trace colors.
1. **Threshold (uV)** detects threshold crossings. **...** sets the detection parameters, and
   **Clear** discards the collected waveforms.
1. **Pause** pauses the display. The bar shows how full the record is.

# [WaveformScope](#tab/waveformscope)

^^^
![The WaveformScope's control panel with numbered controls](../../images/tutorials/view-ephys-data/waveform-control-panel.png)
^^^ The WaveformScope's control panel. The number labels correspond to the list below.

1. **Timebase (s)** sets the time one sweep spans.
1. **Chan. Height (px)**, **Fit**, and **Range** set the row height and the amplitude each row
   spans (**Color** in the heatmap).
1. **Palette** sets the trace colors.
1. **Color Groups** draws neighboring channels in a shared color, in groups of the size beside it.
1. **Heatmap**, **Cursors**, and **Clipping** turn those features on.
1. **Pause** pauses the display. The bar shows how full the record is.

---

The arrow beside **Control Panel** collapses or expands the panel.

> [!NOTE]
> Number fields, such as **Timebase**, **Range**, and **Threshold (uV)**, take effect when you leave
> the field, by pressing <kbd>Enter</kbd> or clicking elsewhere.

### Keys

^^^
![The keyboard, with the keys colored by what they act on](../../images/tutorials/view-ephys-data/keyboard.png)
^^^ The keys, colored by what they act on.

The keys follow one scheme. Keys are ignored while you type in a field.

- <kbd>W</kbd> and <kbd>S</kbd> scroll through the channels, and <kbd>A</kbd> and <kbd>D</kbd>
  move through time while paused.
- <kbd>Shift</kbd> makes each move larger: most of a screen.
- <kbd>Ctrl</kbd> zooms: with <kbd>W</kbd> and <kbd>S</kbd> the row height, with <kbd>A</kbd> and
  <kbd>D</kbd> the timebase.
- <kbd>Alt</kbd> with <kbd>W</kbd> and <kbd>S</kbd> sets the range.

With a channel expanded, <kbd>Q</kbd> and <kbd>E</kbd> expand the previous or next channel.
<kbd>Esc</kbd> cancels a zoom box.

The keys for the probe pane, shanks, threshold crossings, and groups (<kbd>P</kbd>, <kbd>K</kbd>,
<kbd>L</kbd>, <kbd>U</kbd>, <kbd>G</kbd>, and <kbd>1</kbd> to <kbd>9</kbd>) only apply to the
ProbeScopes. <kbd>1</kbd> to <kbd>9</kbd> select a group's electrodes and, pressed twice, fit its
channels to the plot.

### Mouse

^^^
![A mouse, with the gestures of each button and the wheel](../../images/tutorials/view-ephys-data/mouse.png)
^^^ The gestures of each mouse button and the wheel over the plot.

- On an expanded channel, the wheel scrolls its amplitudes, and <kbd>Ctrl</kbd>+wheel magnifies it.
- <kbd>Shift</kbd>+wheel moves through time only while paused.
- To show or hide several channels, drag along their labels.

### Probe pane

> [!NOTE]
> This section doesn't apply to the WaveformScope, which has no probe pane.

The probe pane supports moving, selecting, and measuring as the zoomed view of the configuration
GUI does, with
the same mouse and keyboard actions and rulers, as described in the probe configuration GUI's
[Reference](xref:neuropixels-configuration#reference) section (though it can't change the
probe's configuration). **Ruler** adds a ruler, like **Add** beside **Rulers** in the configuration
GUI. **Fit**, or <kbd>F</kbd> over the probe, fits the selected electrodes' channels to the plot.
The arrow in the pane's top corner, or <kbd>P</kbd>, hides the pane, and dragging the gap beside it
resizes it.

### Bands

> [!NOTE]
> This section doesn't apply to the WaveformScope, which has no bands.

| Band | Neuropixels 2.0 | Neuropixels 1.0 |
| :--- | :--- | :--- |
| `Wideband` | 0.5 Hz to 10 kHz, 30 kHz | 0.2 Hz to 10 kHz, 30 kHz, only with the probe's 300 Hz spike filter off |
| `AP` | Not offered | 300 Hz to 10 kHz, 30 kHz, as the probe records it, only with the probe's 300 Hz spike filter on |
| `Spike` | 300 Hz to 6 kHz, 30 kHz | 300 Hz to 6 kHz, 30 kHz, filtered from `Wideband`, only with the probe's 300 Hz spike filter off |
| `LFP` | 0.5 Hz to 500 Hz, 2.5 kHz | 0.2 Hz to 500 Hz, 2.5 kHz |

Neuropixels 2.0 probes record a wideband signal, and the ProbeScope filters the other bands from it.
Neuropixels 1.0 probes record their own AP and LFP bands. With the probe's spike filter off, its AP
band is wideband instead, and the ProbeScope filters the `Spike` band from it. All bands are in
microvolts. The `AP` and `Spike` bands are high-pass filtered already, so **AC** is disabled for
them.
