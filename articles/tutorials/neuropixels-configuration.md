---
uid: neuropixels-configuration
title: Configuring Neuropixels Probes
---

^^^
![The NeuropixelsV2e configuration GUI after an electrode survey](../../images/tutorials/neuropixels-configuration/np2-hero.png)
^^^ The NeuropixelsV2e configuration GUI after an electrode survey of a recording from mouse hippocampus. Electrode color shows SNR × Rate, which is high on electrodes that detect large, frequent spikes.

This tutorial walks you through configuring Neuropixels probes with the GUIs of the
<xref:OpenEphys.Onix1.ConfigureHeadstageNeuropixelsV2e> and
<xref:OpenEphys.Onix1.ConfigureHeadstageNeuropixelsV1e> nodes, including how to:

- scan for the probes connected to the headstage
- load each probe's calibration files and set its amplifier options: its reference and polarity
  inversion, and, on a Neuropixels 1.0 probe, its gains and spike-band filter
- survey the electrodes for activity and configure each probe's channel map, which sets the
  electrodes it records from
- save the configuration

The screenshots show the NeuropixelsV2e GUI, with data from a recording of area CA1 of mouse
hippocampus with a Neuropixels 2.0 quad-shank probe, from
[DANDI:001470](https://dandiarchive.org/dandiset/001470/draft) (Mohapatra, Leaman, Janssen, Baker,
and van der Meer, CC BY 4.0). The NeuropixelsV1e GUI works the same way, and where the two differ
substantially, this tutorial has a tab for each: select the one for your headstage.

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the Neuropixels 1.0 or 2.0 headstage to a port of the ONIX breakout board, and switch the
  port on.
- Have each probe's calibration files on hand. Each probe's calibration files are named with its
  serial number.

## Getting started with the GUI

A Neuropixels configuration GUI belongs to a headstage configuration node, such as the
`ConfigureHeadstageNeuropixelsV2e` node in the following workflow. To get started, copy the workflow
for your headstage into the Bonsai editor with the clipboard icon at its top right.

# [Neuropixels 1.0](#tab/np1)

::: workflow
![Workflow that configures the NeuropixelsV1e headstage](../../workflows/tutorials/neuropixels-configuration/neuropixels-configuration-np1.bonsai)
:::

# [Neuropixels 2.0](#tab/np2)

::: workflow
![Workflow that configures the NeuropixelsV2e headstage](../../workflows/tutorials/neuropixels-configuration/neuropixels-configuration.bonsai)
:::

---

Double-click the headstage configuration node to open its GUI. The GUI only opens while the workflow
is stopped.

^^^
![The NeuropixelsV2e configuration GUI with a channel map loaded, with its four areas outlined](../../images/tutorials/neuropixels-configuration/np2-anatomy.png)
^^^ The NeuropixelsV2e GUI with a channel map loaded. The number labels correspond to the areas described in the list below.

The GUI has four areas:

1. The **Headstage Control** panel, on the left, holds what applies to the whole headstage: the
   connection to the hardware, the [scan](#scanning-for-probes) for connected probes, which
   probes are enabled, and the [electrode survey](#electrode-survey). The arrow button at its
   top collapses it, to give the other areas more room.
1. The **device tabs**, along the top, select which of the headstage's devices the area below
   shows: one tab for each probe (`NeuropixelsV2A` and `NeuropixelsV2B` on a Neuropixels 2.0
   headstage, `NeuropixelsV1` on a Neuropixels 1.0 headstage), and a tab for the headstage's BNO055
   orientation sensor. A dot on a probe's tab marks a channel map with unsaved changes.
1. The **device configuration area** shows the configuration options of the device whose tab is
   selected. In the screenshot, the `NeuropixelsV2A` tab is selected, so its options are being
   shown: its channel map in the [probe view](#the-probe-view), and beside it, the probe's
   **Probe Settings** and the controls for editing its channel map. The probe view appears once the
   probe has a [channel map](#probeinterface-file).
1. The **Log**, at the bottom, lists what the GUI does, such as the part and serial numbers a scan
   finds, and any warnings and errors, such as why a scan failed. To copy lines, click them (hold
   <kbd>Shift</kbd> or <kbd>Ctrl</kbd> to select several), then press
   <kbd>Ctrl</kbd>+<kbd>C</kbd>, or right-click and choose **Copy Selected**. To copy the whole log,
   right-click any text and choose **Copy All**. The arrow button beside **Log** collapses it.

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

### The probe view

Once a probe has a [channel map](#probeinterface-file), its tab shows the probe view, where
you see the probe's electrodes, choose the ones to record from, and see the
[electrode survey](#electrode-survey)'s results:

^^^
![The tab of a probe once a file is loaded, with the minimap, the zoomed view, the mouse cursor's position, and the options on the right outlined](../../images/tutorials/neuropixels-configuration/np2-view.png)
^^^ The tab of `NeuropixelsV2A` once a file is loaded. The number labels correspond to the parts listed above.

1. The **minimap** shows the whole probe, with a yellow box around the part shown in the zoomed
   view. Drag in it to move the zoomed view.
1. The **zoomed view** is drawn to scale, in micrometers.
1. The mouse cursor's position is shown in the zoomed view's lower right corner.
1. On the right are the probe's options:
   - the ProbeInterface file controls, to create, open, and save the file
   - **Preset**, to load a ready-made channel map
   - **Channel Mapping**, to enable and pin the selected electrodes
   - **Probe Settings**, such as the gain calibration file and reference
   - **Electrode Survey**, to color the probe by the survey's results
   - **Rulers**, to measure distances across the probe
   - **Contact Info**, the details of the selected electrodes

### Mouse and keyboard actions

You move around the probe view and select electrodes with the mouse, and most controls in the tab
have a key. The figures below show every mouse and keyboard action.

^^^
![A mouse, with the gestures of each button and the wheel](../../images/tutorials/neuropixels-configuration/mouse.png)
^^^ The gestures of each mouse button and the wheel over the probe view.

^^^
![The keyboard, with the GUI's keys colored by what they act on](../../images/tutorials/neuropixels-configuration/keyboard.png)
^^^ The GUI's keys, colored by what they act on.

- Keys act on the current tab and are ignored while you type in a field.
- <kbd>B</kbd> works with the mouse cursor over the probe view.
- <kbd>Esc</kbd> first cancels a box or ruler being drawn, then clears the selection, then cancels
  the GUI.

### Rulers

To measure between two points on the probe, click **Add** next to **Rulers**, or press
<kbd>R</kbd>, then drag from one point to the other. A ruler gives the distance across the probe
(`x`), along it (`y`), and in a straight line (`r`), in µm, and its angle. Click a ruler to select
it, and press <kbd>Delete</kbd> to remove it. **Clear**, or <kbd>Shift</kbd>+<kbd>Delete</kbd>,
removes every ruler. Rulers aren't saved.

^^^
![A ruler in the zoomed view, from the bottom left enabled electrode to the top right one](../../images/tutorials/neuropixels-configuration/np2-ruler.png)
^^^ A ruler from the center of the bottom left enabled electrode, on shank 0, to the center of the top right one, on shank 3.

### Where settings are saved

The channel map, electrode metadata, and hardware settings are stored in two places, which are
saved at different times:

| Settings | Stored in | Saved when |
| :--- | :--- | :--- |
| The port and port voltage, which probes are enabled, each probe's **Probe Settings**, and the path to each probe's ProbeInterface file | The headstage configuration node's properties, in the `.bonsai` workflow file | Clicking **OK** or closing the GUI with **X** applies them to the node. They're written to disk when you save the workflow in the Bonsai editor. |
| Each probe's channel map, which electrodes are enabled and pinned, and the electrode survey's settings and results | The probe's [ProbeInterface](https://probeinterface.readthedocs.io/en/main/format_spec.html) file | Written to disk when you click **Save** in the probe's tab, or press <kbd>Ctrl</kbd>+<kbd>S</kbd> in the GUI. If you click **OK** with unsaved changes, the GUI asks whether to save them. |

Clicking **Cancel**, or pressing <kbd>Esc</kbd>, puts the node's properties back as they were when
the GUI opened, but doesn't undo changes already saved to a ProbeInterface file. The connection
settings **Driver**, **Slot**, and **Permissive validation** aren't saved anywhere: they're reset
each time the GUI opens.

## Configuring probes

### Scanning for probes

The first step, before editing the configuration, is to find out which probes are connected to the
headstage. A scan reads their part numbers and serial numbers, so that the GUI can load the probe
geometry and default channel map for each probe's model, list the matching calibration files, and
warn when a software configuration doesn't match the hardware.

1. The GUI opens its own connection to the ONIX hardware, outside the workflow, so that it can scan
   and run the [electrode survey](#electrode-survey). Before scanning, check this connection
   under **Hardware configuration**, and click **Edit** to change it:
   - the **Driver** and **Slot**, equivalent to the `Driver` and `Index` properties of
     [CreateContext](xref:OpenEphys.Onix1.CreateContext). They're reset to `riffa` and 0 each time
     the GUI opens.
   - the **Port** and the port voltage, which also set the headstage node's `Port` and
     `PortVoltage` properties.
   - **Permissive validation**, which lets you scan and survey despite a mismatch such as a
     calibration file for another probe. It's unchecked each time the GUI opens, and doesn't change
     the workflow's `ValidationLevel`.
1. Click **Scan**. The GUI reads the part and serial numbers of detected probes, without configuring
   or streaming, and lists the result for each of the headstage's probes.
   **Cancel** stops the scan.
   - A detected probe is listed in green, with its part number and serial number. If its tab
     already holds a [channel map](#probeinterface-file) for a different probe, amber text
     beside it says so, because the workflow won't run until they match.
   - If a detected probe is enabled and has no ProbeInterface file yet, the GUI offers to create
     one with the probe geometry and default channel map for its model. Click **Yes**, or create
     or open one later, as described in
     [ProbeInterface file](#probeinterface-file).
   - A port with nothing plugged in is listed as *not detected*.
1. Under **Enabled probes**, uncheck any probes you don't want enabled. For example, on a
   Neuropixels 2.0 headstage with only one probe plugged in, disable the other probe. A disabled
   probe isn't configured, recorded, or surveyed, and its tab's controls are grayed out.

^^^
![The upper left of the GUI after a scan, with the Headstage Control panel and the probe tabs](../../images/tutorials/neuropixels-configuration/np2-scanned.png)
^^^ The Headstage Control panel after a scan that found an NP2014 for `NeuropixelsV2A` and nothing for `NeuropixelsV2B`, which is then disabled. The number labels correspond to the steps described in the ordered list above.

### Probe settings

The settings under **Probe Settings**, on the right of the probe's tab, determine how its data is
corrected, referenced, and scaled.

# [Neuropixels 1.0](#tab/np1)

1. Under **Gain Calibration File** and **ADC Calibration File**, click **Open...** and choose the
   files that match your probe's serial number to ensure data accuracy. After a scan, the file
   browser shows the files named with the probe's serial number by default.
1. Choose the **Spike Gain** and **LFP Gain**. Higher gains resolve smaller signals but clip sooner.
   The defaults, 1000x and 50x, suit most recordings.
1. Choose the **Reference**, the signal every recording channel is measured against.
1. Leave **300 Hz spike-band high-pass filter** checked unless you need the spike band below
   300 Hz. The survey always records with it on.
1. Leave **Invert polarity** checked. Neuropixels amplifiers invert the signal, and this flips it
   back, so spikes are negative.

^^^
![The Probe Settings of a Neuropixels 1.0 probe, on the right of its tab](../../images/tutorials/neuropixels-configuration/np1-settings.png)
^^^ The settings of `NeuropixelsV1` are on the right of its tab. The number labels correspond to the steps described in the ordered list above.

# [Neuropixels 2.0](#tab/np2)

1. Under **Gain Calibration File**, click **Open...** and choose the gain calibration file to ensure
   data accuracy. After a scan, the file browser shows the files named with the probe's serial
   number by default.
1. Choose the **Reference**, the signal every recording channel is measured against. With `Tip`,
   check which shanks' tips to use.
1. Leave **Invert polarity** checked. Neuropixels amplifiers invert the signal, and this flips it
   back, so spikes are negative.

^^^
![The Probe Settings of a Neuropixels 2.0 probe, on the right of its tab](../../images/tutorials/neuropixels-configuration/np2-settings.png)
^^^ The settings of `NeuropixelsV2A` are on the right of its tab. The number labels correspond to the steps described in the ordered list above.

---

### ProbeInterface file

Each probe's channel map is stored in a
[ProbeInterface](https://probeinterface.readthedocs.io/en/main/format_spec.html) file, along with
the probe's geometry (the position, shape, and shank of each of its electrodes), its part and serial
numbers, which electrodes are pinned, and the results of the electrode survey. The workflow loads
this file each time it starts.

If the node already has a ProbeInterface file, the GUI loads it when it opens. Otherwise, create or
open one in any of these ways:

- Click **Yes** when the GUI offers to create one after a scan, or later click
  **Create new config.** beside the detected probe in the Headstage Control panel. Either creates a
  ProbeInterface file with the probe geometry and default channel map for the model the scan
  detected.
- Choose a probe model from **New** in the tab to create one for that model yourself.
- Click **Open...** to open a saved ProbeInterface file, with its channel map, pins, and survey
  results.

Creating or opening a ProbeInterface file replaces the one already in the tab. A new file, and any
edits, aren't written to disk until you [save it](#saving).

^^^
![The GUI after Create new config., with the controls for creating and opening a file enlarged below it](../../images/tutorials/neuropixels-configuration/np2-file.png)
^^^ The GUI once a ProbeInterface file is loaded. For clarity, the outlined areas are shown enlarged below the screenshot: **Create new config.** in the Headstage Control panel (left), and **New** and **Open...** in the tab of `NeuropixelsV2A` (right).

Once a ProbeInterface file is loaded, the [probe view](#the-probe-view) appears.

### Electrode survey

The electrode survey records briefly from every electrode, one bank at a time, on all enabled probes
at once, so that every electrode can be checked for activity before you choose the electrodes to
record from. For each bank, it waits 5 s for the amplifiers to settle, then records for the
**Time per bank (s)** and detects spikes as threshold crossings. From these, it measures each
electrode's SNR and rate of threshold crossings, and shows them as colors on the probe view.

1. In the Headstage Control panel, set the **Spike threshold (uV)**, the voltage a signal must
   cross to count as a spike, and the **Time per bank (s)**, the time each bank is recorded for.
   Longer times give steadier measurements but make the survey take longer.
1. To also keep the data the survey recorded for later inspection, check **Record raw data**. This
   writes a `<file name>_<date-time>_survey-data` folder next to the ProbeInterface file, with two
   files for each shank and bank:
   - an `.arrow` file of its unfiltered data, including the settling time, which you can load by
     following
     [Loading Arrow files in Python](xref:data-frame-writer#loading-arrow-files-in-python)
   - a `.json` ProbeInterface file of the channel map it was recorded with, which you can load by
     following the
     [probeinterface documentation](https://probeinterface.readthedocs.io/en/main/api.html#probeinterface.read_probeinterface)

   **Record raw data** is available once at least one enabled probe's ProbeInterface file has been
   [saved](#saving).
1. To survey only some banks and save time, check **Select banks to survey (B)**, or press
   <kbd>B</kbd> over the probe view, and drag across the banks to include.
1. Click **Start Survey**. Every enabled probe needs a ProbeInterface file loaded in its tab (a new,
   unsaved one is enough) and its calibration files. **Cancel** stops the survey.
1. In the tab, check **Show activity colors**, or press <kbd>A</kbd>, to color each electrode by
   what the survey measured, and choose what to color by:
   - **SNR**: the size of its spikes relative to its noise, which is highest close to a neuron,
     however often that neuron fires
   - **Firing Rate (Hz)**: how often the signal crosses the threshold, which noise also contributes
     to
   - **SNR × Rate**: high only where spikes are both large and frequent, so usually the best guide

^^^
![The survey controls in the Headstage Control panel and in the probe's tab](../../images/tutorials/neuropixels-configuration/np2-survey.png)
^^^ The survey controls in the Headstage Control panel and in the tab of `NeuropixelsV2A`, after a survey. For clarity, the outlined areas are shown enlarged below the screenshot. The number labels correspond to the steps described in the ordered list above.

The survey counts threshold crossings, not sorted units, so treat its numbers as a guide to where
activity is. Its results are kept with the ProbeInterface file: when you open the file again, the
GUI shows them, and warns if they're over a day old or were measured with different settings. If a
scan finds a different serial number, the GUI hides them and says so in the log.

### Channel map

A probe's channel map sets which of its electrodes are recorded: it assigns one electrode to each of
the probe's recording channels. A probe has many more electrodes than its 384 recording channels.
Each channel is multiplexed across a fixed set of electrodes, one in each bank, and records from one
of them at a time. You choose which electrodes to record from. All 384 channels always record, so
each always has exactly one electrode enabled: enabling an electrode disables the previously enabled
one that shares its channel. Your choice is written to the hardware each time the workflow starts.

1. After a survey, drag the lower handle of the color scale up until only the highest values stand
   out, so that the electrodes with large, frequent spikes are easy to find.
1. Select electrodes in the probe view: click one, or drag a box over several. Hold <kbd>Shift</kbd>
   to add to the selection, or <kbd>Ctrl</kbd>+<kbd>Shift</kbd> to remove from it.
1. Click **Enable (E)** to record from the selected electrodes. Enabling more electrodes later, for
   example to add another region, disables any of these electrodes that share a channel with the new
   ones. To keep the selected electrodes no matter what you enable afterward, click
   **Enable & Pin (P)** instead. This pins each electrode's channel to that electrode, so the other
   electrodes that share the channel are blocked from being selected until the pin is released.

^^^
![The probe view and tab with the most active electrodes of shank 0 enabled](../../images/tutorials/neuropixels-configuration/np2-electrodes.png)
^^^ The most active stretch of shank 0 selected and enabled. The number labels correspond to the steps described in the ordered list above.

To check what your choice records, hold **Show Enabled Only (H)**, or hold <kbd>H</kbd>. While
held, only the enabled electrodes keep their survey colors, and the others are drawn as if they had
no survey result, so you can see how much of the activity your channel map records.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/neuropixels-configuration/np2-show-enabled-only.webm" type="video/webm">
</video>
^^^ Holding <kbd>H</kbd> after a survey: only the enabled electrodes keep their activity colors.

**Contact Info**, at the bottom of the tab, describes the selected electrodes, or the one under
the mouse cursor: their indices, channels, shanks, banks, positions, and survey measurements, as
well as whether they're pinned or blocked. For a blocked electrode, it names the electrode holding
its channel, with a button to release that pin.

Instead of selecting electrodes by hand, you can choose a ready-made selection from **Preset**,
such as one bank or, on a multi-shank probe, the same stretch of every shank. It replaces the
enabled electrodes and clears any pins.

The video below demonstrates navigating the probe view as well as electrode selection and
deselection, enabling, pinning, and unblocking:

1. Press <kbd>A</kbd> to show the survey's activity colors.
1. Drag over the active stretch of shank 1 to select it.
1. <kbd>Shift</kbd>+drag to add shank 2.
1. <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+drag to remove the lower part of shank 2.
1. Press <kbd>A</kbd> to hide the colors, then <kbd>P</kbd> to pin the selection, which blocks
   electrodes at the top of shank 0.
1. Drag over the blocked electrodes and click **Unpin N Blocking Contacts** in **Contact Info**.
   For a single blocked electrode, the button reads **Unpin Contact N**.
1. Drag over them again and press <kbd>E</kbd> to enable them.
1. Zoom in with <kbd>Ctrl</kbd>+wheel, middle-drag to move the probe, drag in the minimap, and right
   double-click to zoom out.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/neuropixels-configuration/np2-select-electrodes.mp4" type="video/mp4">
</video>
^^^ Choosing electrodes and moving around the probe view, in the order of the steps above.

For every mouse and keyboard action, see
[Mouse and keyboard actions](#mouse-and-keyboard-actions).

> [!NOTE]
> Neuropixels 1.0 UHD probes don't let you choose electrodes one at a time. UHD fixed probes
> (`NP1100`, `NP1120` to `NP1123`) have exactly 384 electrodes, always enabled. The UHD switchable
> probe (`NP1110`) switches its electrodes in tiles: choose a **Preset**, which sets which of its 8
> columns are on, and move the selection up the probe with **Offset**, which stops at the last bank.
> The column indicator beside it only shows the preset's columns, and can't be changed directly.

### Saving

Save the channel map to its ProbeInterface file before closing the GUI: the workflow loads it from
the file when it starts. A tab with unsaved changes is marked with a dot, and says so at its top
right. Click **Save**, or press <kbd>Ctrl</kbd>+<kbd>S</kbd>. If there's no file yet, choose where
to save one. Next to the workflow is a good place.

Click **OK** at the bottom of the GUI, or **X** at its top right, to apply the settings to the
headstage configuration node. If a channel map has unsaved changes, the GUI asks whether to save
them first. If that probe is enabled and its ProbeInterface file hasn't been saved yet, it also
warns that the workflow won't run without it. Then save the workflow in the Bonsai editor, so that
the node's settings are kept the next time you open it. See
[Where settings are saved](#where-settings-are-saved).

Your probe is now configured. The next time you
[start the workflow](xref:workflow-editor#starting-the-workflow), it records from the electrodes
you chose. To watch their signals live, laid out on the probe, see
[Viewing Neuropixels Data](xref:view-neuropixels-data).

