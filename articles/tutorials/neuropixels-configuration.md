---
uid: neuropixels-configuration
title: Configuring Neuropixels Probes
---

^^^
![The NeuropixelsV2e configuration GUI after an electrode survey](../../images/tutorials/neuropixels-configuration/np2-hero.png)
^^^ The NeuropixelsV2e configuration GUI after an electrode survey of a recording from mouse hippocampus. Electrode color shows SNR × Rate, which is high where an electrode records large, frequent spikes, so that you can select electrodes that are measuring the most activity to record from.

This tutorial walks you through configuring Neuropixels probes with the GUIs of the
<xref:OpenEphys.Onix1.ConfigureHeadstageNeuropixelsV2e> and
<xref:OpenEphys.Onix1.ConfigureHeadstageNeuropixelsV1e> nodes, including how to:

- scan for the probes connected to the headstage
- adjust each probe's signal settings: its calibration files, reference and polarity inversion, and
  on a Neuropixels 1.0 probe, its gains and spike-band filter as well
- survey the electrodes for activity and choose the electrodes to record from, saving both to a
  [ProbeInterface](https://probeinterface.readthedocs.io/en/main/format_spec.html) file
- save the configuration

> [!TIP]
> Each GUI element has a tooltip that describes its function, shown when you hover over it with
> your mouse cursor.

The screenshots show the NeuropixelsV2e GUI, with data from a recording of area CA1 of a mouse
hippocampus with a Neuropixels 2.0 quad-shank probe, from
[DANDI:001470](https://dandiarchive.org/dandiset/001470/draft) (Mohapatra, Leaman, Janssen, Baker
and van der Meer, CC BY 4.0). The NeuropixelsV1e GUI works the same way, and where the two differ
substantially, this tutorial has a tab for each: select the one for your headstage.

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the Neuropixels 1.0 or 2.0 headstage to a port of the ONIX breakout board, and switch the
  port on.
- Have each probe's calibration files on hand. A probe's respective calibration file(s) should
  match its serial number.

## Set up the workflow

Copy the following workflow for your headstage into the Bonsai editor with the clipboard icon at its
top right. The headstage configuration node in the top-level chain provides a GUI for configuring
Neuropixels probes.

# [Neuropixels 1.0](#tab/np1)

::: workflow
![Workflow that configures the NeuropixelsV1e headstage](../../workflows/tutorials/neuropixels-configuration/neuropixels-configuration-np1.bonsai)
:::

# [Neuropixels 2.0](#tab/np2)

::: workflow
![Workflow that configures the NeuropixelsV2e headstage](../../workflows/tutorials/neuropixels-configuration/neuropixels-configuration.bonsai)
:::

---

## Configure the probes

### Open the GUI

To open the configuration GUI, double-click the headstage configuration node before starting the
workflow.

^^^
![The NeuropixelsV2e configuration GUI when opened for the first time](../../images/tutorials/neuropixels-configuration/np2-empty.png)
^^^ The NeuropixelsV2e GUI when opened for the first time, with a tab for each of its two probes. The NeuropixelsV1e GUI has a single probe tab, `NeuropixelsV1`.

### Scan and enable probes

The first step, before editing the configuration, is to find out which probes are connected to the
headstage. A scan reads their part numbers and serial numbers, so that the GUI can automatically
select the correct probe geometry to load, list the matching calibration files, and warn when a
software configuration doesn't match the hardware.

1. The GUI opens its own connection to the ONIX hardware, outside the workflow, so that it can scan
   and run the [electrode survey](#survey-the-electrodes). Before scanning, check this connection
   under **Hardware configuration**, and click **Edit** to change it:
   - the **Driver** and **Slot**, as for the `Driver` and `Index` properties of
     [CreateContext](xref:OpenEphys.Onix1.CreateContext). They're reset to `riffa` and 0 each time
     the GUI opens.
   - the **Port** and the port voltage, which also set the headstage node's `Port` and
     `PortVoltage` properties.
   - **Permissive validation**, which lets you scan and survey despite a mismatch such as a
     calibration file for another probe. It's unchecked each time the GUI opens, and doesn't change
     the workflow's `ValidationLevel`.
1. Click **Scan**. The GUI reads the part and serial numbers of detected probes, without configuring
   or streaming, and lists the result for each of the headstage's ports. **Cancel** stops the scan.
   - A detected probe is listed in green, with its part number and serial number. If its tab
     already holds a [ProbeInterface file](#create-and-edit-a-probeinterface-file) for a different
     probe, amber text beside it says so, because the workflow won't run until they match.
   - If a detected probe is enabled and its tab has no ProbeInterface file yet, the GUI offers to
     load the default ProbeInterface file for its model. You can click **Yes** to load this
     automatically selected probe geometry, or defer until
     [Create or open the file](#create-or-open-the-file).
   - A port with nothing plugged in is listed as *not detected*.
1. Under **Enabled probes**, uncheck any probes you don't want enabled. For example, on a
   Neuropixels 2.0 headstage with only one probe plugged in, disable the other probe. A disabled
   probe isn't configured, recorded or surveyed. Clicking the tab of a disabled probe will show its
   controls as greyed out.

^^^
![The upper left of the GUI after a scan, with the Headstage Control panel and the probe tabs](../../images/tutorials/neuropixels-configuration/np2-scanned.png)
^^^ The Headstage Control panel after a scan that found an NP2014 for `NeuropixelsV2A` and nothing for `NeuropixelsV2B`, which is then disabled. The number labels correspond to the steps described in the ordered list above.

After scanning, the **Log** at the bottom of the GUI prints the part number and serial number of
each detected probe, or why the scan failed. More generally, the log prints the GUI's actions,
warnings and errors. To copy lines from the log, click them, with <kbd>Shift</kbd> or
<kbd>Ctrl</kbd> to select several, then press <kbd>Ctrl</kbd>+<kbd>C</kbd> or right-click and
choose **Copy Selected**. To copy the whole log, right-click any text and choose **Copy All**. The
arrow button beside **Log** collapses it, to give the probe view more room.

### Adjust the probe's signal settings

The settings under **Probe Settings**, on the right of the tab, determine how data is
corrected, referenced and scaled.

# [Neuropixels 1.0](#tab/np1)

1. Under **Gain Calibration File** and **ADC Calibration File**, click **Open...** and choose the
   files that match your probe's serial number to ensure data accuracy. After a scan, the file
   browser shows only the files named with the probe's serial number.
1. Choose the **Spike Gain** and **LFP Gain**. Higher gains resolve smaller signals but clip sooner.
   The defaults, 1000x and 50x, suit most recordings.
1. Choose the **Reference**, the signal every recording channel is measured against.
1. Leave **300 Hz spike-band high-pass filter** checked unless you need the spike band from DC. The
   survey always records with it on.
1. Leave **Invert polarity** checked. Neuropixels amplifiers invert the signal, and this flips it
   back, so spikes are negative.

^^^
![The Probe Settings of a Neuropixels 1.0 probe, on the right of its tab](../../images/tutorials/neuropixels-configuration/np1-settings.png)
^^^ The settings of `NeuropixelsV1` are on the right of its tab. The number labels correspond to the steps described in the ordered list above.

> [!NOTE]
> All the configuration described thus far is saved in the `.bonsai` workflow file as properties
> of the headstage configuration node. This includes:
>
> - the port and the port voltage
> - whether the probe is enabled
> - the gain and ADC calibration file paths
> - the spike and LFP gains
> - the reference
> - whether the 300 Hz spike-band filter is on
> - polarity inversion
>
> The ProbeInterface file path, which is discussed in the next section, is also saved in the
> workflow file.

# [Neuropixels 2.0](#tab/np2)

1. Under **Gain Calibration File**, click **Open...** and choose the gain calibration file to ensure
   data accuracy. After a scan, the file browser shows only the files named with the probe's
   serial number.
1. Choose the **Reference**, the signal every recording channel is measured against. With `Tip`,
   check the shanks whose tips to use.
1. Leave **Invert polarity** checked. Neuropixels amplifiers invert the signal, and this flips it
   back, so spikes are negative.

^^^
![The Probe Settings of a Neuropixels 2.0 probe, on the right of its tab](../../images/tutorials/neuropixels-configuration/np2-settings.png)
^^^ The settings of `NeuropixelsV2A` are on the right of its tab. The number labels correspond to the steps described in the ordered list above.

> [!NOTE]
> All the configuration described thus far is saved in the `.bonsai` workflow file as properties
> of the headstage configuration node. This includes:
>
> - the port and the port voltage
> - which probes are enabled
> - the gain calibration file paths
> - the references, and the shanks of a `Tip` reference
> - polarity inversion
>
> The ProbeInterface file paths, which are discussed in the next section, are also saved in the
> workflow file.

---

### Create and edit a ProbeInterface file

A ProbeInterface file describes a probe's geometry: the position, shape and shank of each of its
electrodes. OpenEphys.Onix1 also uses it to store the probe's part and serial numbers, and
electrode-specific information such as which electrodes are enabled and pinned and the results of
the electrode survey. This section will cover what these electrode-specific configurations
mean.

#### Create or open the file

If the node already has a ProbeInterface file, the GUI loads it when opened. Otherwise, load one
in any of these ways:

- Click **Yes** when the GUI offers a default ProbeInterface file after a scan, or later click
  **Create new config.** beside the probe in the Headstage Control panel. With either option, the
  GUI automatically selects the geometry of the probe model the scan detected.
- Choose a default ProbeInterface file yourself from **New** in the tab.
- Click **Open...** to load an existing file, with its enabled electrodes, pins and survey results
  if saved.

Loading a ProbeInterface file replaces the one in the tab if you had already loaded one. Any edits
to a ProbeInterface file aren't written to a file until you
[save it](#save-the-probeinterface-file).

^^^
![The GUI after Create new config., with the controls for creating and opening a file zoomed-in below it](../../images/tutorials/neuropixels-configuration/np2-file.png)
^^^ The GUI once a ProbeInterface file is loaded. The outlined areas are zoomed-in below the GUI: **Create new config.** in the Headstage Control panel (left), and **New** and **Open...** in the tab of `NeuropixelsV2A` (right).

Once a file is loaded, the probe view appears:

1. The **minimap** shows the whole probe, with a yellow box around the part shown in the zoomed
   view. Drag in it to move the zoomed view.
1. The **zoomed view** is drawn to scale, in micrometers.
1. The pointer's position is shown in the zoomed view's lower right corner.
1. On the right are more options: **Preset**, **Electrode Selection**, **Electrode Survey**,
   **Contact Info** and **Rulers**.

The options on the right allow:

- editing the ProbeInterface file, which stores which electrodes to record from, and which the
  workflow loads when it starts
- changing the view of the probe
- reading the details of the selected electrodes
- taking distance measurements across the probe

To give the probe view more room, collapse the Headstage Control panel with its arrow button.

^^^
![The tab of a probe once a file is loaded, with the minimap, the zoomed view, the pointer's position and the options on the right outlined](../../images/tutorials/neuropixels-configuration/np2-view.png)
^^^ The tab of `NeuropixelsV2A` once a file is loaded. The number labels correspond to the parts listed above.

#### Survey the electrodes

A probe can only record from a fraction of its electrodes at once, and activity varies along its
length, so it's useful to know which electrodes pick up the most activity before choosing which ones
to record from. The electrode survey helps with this. On every enabled probe, it records briefly
from each bank in turn, after 5 s for the amplifiers to settle, and detects spikes as threshold
crossings. From these, it measures each electrode's SNR and rate of threshold crossings. Shown as
colors on the probe view, these measurements point you to the electrodes that are likely to record
the most activity.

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
1. Click **Start Survey**. Every enabled probe is surveyed at once, and each needs a ProbeInterface
   file. Each bank records for 5 s while the amplifiers settle, then for **Time per bank (s)**.
   **Cancel** stops the survey.
   - To survey only some banks and save time, first check **Select banks to survey (B)**, or press
     <kbd>B</kbd> over the probe view, and drag across the banks to include.
1. In the tab, check **Show activity colors (A)** to color each electrode by what the survey
   measured, and choose what to color by:
   - **SNR**: the size of its spikes relative to its noise, which is highest close to a neuron,
     however often that neuron fires
   - **Firing Rate (Hz)**: how often the signal crosses the threshold, which noise also adds to
   - **SNR × Rate**: high only where spikes are both large and frequent, so usually the best guide

^^^
![The survey controls in the Headstage Control panel and in the probe's tab](../../images/tutorials/neuropixels-configuration/np2-survey.png)
^^^ The survey controls in the Headstage Control panel and in the tab of `NeuropixelsV2A`, after a survey. The outlined areas are zoomed-in below the GUI. The number labels correspond to the steps described in the ordered list above.

The survey counts threshold crossings, not sorted units, so treat its numbers as a guide to where
activity is. Its results are kept with the ProbeInterface file: when you open the file again, the
GUI shows them, and warns if they're over a day old or were measured with different settings. If a
scan finds a different serial number, it hides them and says so in the log.

#### Choose the electrodes to record from

A probe has many more electrodes than its 384 recording channels. Each channel is multiplexed
across a fixed set of electrodes, one in each bank, and records from one of them at a time. You
must choose which electrodes you would like to record from. All 384 channels always record, so each
always has exactly one electrode enabled: enabling an electrode disables the previously enabled one
that shares its channel. Your choice is written to the hardware each time the workflow starts.

1. After a survey, drag the lower handle of the color scale up until only the highest values stand
   out, so that the electrodes with large, frequent spikes are easy to find.
1. Select electrodes in the probe view: click one, or drag a box over several. Hold <kbd>Shift</kbd>
   to add to the selection, or <kbd>Ctrl</kbd>+<kbd>Shift</kbd> to remove from it.
1. Click **Enable (E)** to record from the selected electrodes. Enabling more electrodes later, for
   example to add another region, disables any of these electrodes that share a channel with the new
   ones. To keep the selected electrodes no matter what you enable afterwards, click
   **Enable & Pin (P)** instead. This pins each electrode's channel to that electrode, so the other
   electrodes that share the channel are blocked from being selected until the pin is released.

^^^
![The probe view and tab with the most active electrodes of shank 0 enabled](../../images/tutorials/neuropixels-configuration/np2-electrodes.png)
^^^ The most active stretch of shank 0 selected and enabled. The number labels correspond to the steps described in the ordered list above.

**Contact Info**, at the bottom of the tab, describes the selected electrodes, or the one
under the pointer: their indices, channels, shanks, banks, positions and survey measurements, and
whether they're pinned or blocked. For a blocked electrode, it names the electrode holding its
channel, with a button to release that pin.

Instead of selecting electrodes by hand, you can choose a ready-made selection from **Preset**,
such as one bank, or on a multi-shank probe the same stretch of every shank. It replaces the
selection and clears any pins.

The video below demonstrates navigating the probe view as well as electrode selection and
deselection, enabling, pinning, and unblocking:

1. Press <kbd>A</kbd> to show the survey's activity colors.
1. Drag over the active stretch of shank 1 to select it.
1. <kbd>Shift</kbd>+drag to add shank 2.
1. <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+drag to remove the lower part of shank 2.
1. Press <kbd>A</kbd> to hide the colors, then <kbd>P</kbd> to pin the selection, which blocks
   electrodes at the top of shank 0.
1. Drag over the blocked electrodes and click **Unpin Blocking Contacts** in **Contact Info**.
1. Drag over them again and press <kbd>E</kbd> to enable them.
1. Zoom in with <kbd>Ctrl</kbd>+wheel, middle-drag to move the probe, drag in the minimap, and right
   double-click to zoom out.

^^^
<video controls style="width:100%">
  <source src="../../images/tutorials/neuropixels-configuration/np2-select-electrodes.mp4" type="video/mp4">
</video>
^^^ Choosing electrodes and moving around the probe view, in the order of the steps above.

For every mouse and keyboard action, see the [Reference](#reference).

> [!NOTE]
> Neuropixels 1.0 UHD probes don't let you choose electrodes one at a time. UHD fixed probes
> (`NP1100`, `NP1120` to `NP1123`) have exactly 384 electrodes, always enabled. The UHD switchable
> probe (`NP1110`) switches its electrodes in tiles: choose a **Preset**, which sets which of its 8
> columns are on, and move it up the probe with **Offset**, which stops at the last bank. The
> column indicator beside it only shows the preset's columns, and can't be changed directly.

#### Save the ProbeInterface file

The configuration made above, such as which electrodes to record from, is loaded from the file when
the workflow starts. Save it before closing the GUI. A tab with unsaved changes is marked with a
dot, and says so at its top right. Click **Save**, or press <kbd>Ctrl</kbd>+<kbd>S</kbd>. If
there's no file yet, choose where to save one. Next to the workflow is a good place.

> [!NOTE]
> All configuration parameters described in
> [Create and edit a ProbeInterface file](#create-and-edit-a-probeinterface-file) are saved in the
> ProbeInterface file, not in the `.bonsai` workflow file. This includes:
>
> - which electrodes are enabled and pinned
> - each electrode's spike amplitude, firing rate and noise, from the survey
> - which banks were surveyed
> - the survey's spike threshold, time per bank and date
> - the serial number of the surveyed probe

### Save the probe configuration

Now that you've edited the probe configuration, apply the changes to the workflow by clicking
**OK** at the bottom of the GUI or **X** at its top right. If you have unsaved changes, the GUI asks
whether to save them before it closes. If they have no ProbeInterface file to go to yet, it offers
to save them to a new one, and warns that the workflow won't run without it. Clicking **Cancel** or
pressing <kbd>Esc</kbd> instead puts back the node's properties as they were when the GUI opened,
but it won't undo a ProbeInterface file you've already saved. Finally, save the workflow, so that
the settings are kept the next time you open it.

Your probe is now configured. The next time you
[start the workflow](xref:workflow-editor#starting-the-workflow), it records from the electrodes
you chose. To watch their signals live, laid out on the probe, see
[Viewing Ephys and Analog Data](xref:view-ephys-data).

## Reference

### Mouse actions

^^^
![A mouse, with the gestures of each button and the wheel](../../images/tutorials/neuropixels-configuration/mouse.png)
^^^ The gestures of each mouse button and the wheel over the probe view.

- Clicking away from the electrodes also clears the selection.
- The ProbeScope's probe pane is a [zoomed view](#create-or-open-the-file) without the minimap, and
  works the same way. See [Viewing Ephys and Analog Data](xref:view-ephys-data#probe-pane).

### Keyboard actions

^^^
![The keyboard, with the GUI's keys colored by what they act on](../../images/tutorials/neuropixels-configuration/keyboard.png)
^^^ The GUI's keys, colored by what they act on.

- Keys act on the tab you're in, and not while you're typing in a field.
- <kbd>B</kbd> works with the pointer over the probe view.
- <kbd>Esc</kbd> first cancels a box or ruler being drawn, then clears the selection, then cancels
  the GUI.

### Rulers

To measure between two points on the probe, click **Add** next to **Rulers**, or press
<kbd>R</kbd>, then drag from one point to the other. A ruler gives the distance across the probe
(`x`), along it (`y`) and in a straight line (`r`), in µm, and its angle. Click a ruler to select
it, and press <kbd>Delete</kbd> to remove it. **Clear**, or <kbd>Shift</kbd>+<kbd>Delete</kbd>,
removes every ruler. Rulers aren't saved.
