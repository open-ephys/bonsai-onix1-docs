---
uid: view-ephys-data
title: Viewing Ephys and Analog Data
---

^^^
![Two separate, overlapping WaveformScope windows: one showing ephys data, and one showing an analog input with a 5 kHz sine wave](../../images/tutorials/view-ephys-data/waveform-hero.png)
^^^ Two separate, overlapping WaveformScope windows: behind, channels 16 to 44 of ephys data at a 1 s timebase; in front, one analog input of the ONIX breakout board at a 2 ms timebase.

The [WaveformScope](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html)
shows any stream of multichannel matrices. This tutorial uses it to look at two ONIX data sources: a
headstage's amplifier channels and the [breakout board's analog inputs](xref:breakout_analog-io).

> [!TIP]
> Neuropixels probes have their own visualizers. See [Viewing Neuropixels Data](xref:view-neuropixels-data).

## Prerequisites

- [Install or update](xref:install-configure-bonsai#installing-packages) to the latest
  `OpenEphys.Onix1.Design` package.
- Connect the hardware that produces your data, such as a headstage on a port of the ONIX breakout
  board, and switch the port on.

## Getting started with the WaveformScope

A WaveformScope takes a matrix with a row for each channel and a column for each sample, which is
how OpenEphys.Onix1 organizes its ephys and analog data.
[Select the member](xref:visualize-data#select-data-members) of the data frame that holds the
data: `AmplifierData` from the <xref:OpenEphys.Onix1.Rhd2000DataFrame> of an
<xref:OpenEphys.Onix1.Rhd2164Data> node, or `AnalogData` from the
<xref:OpenEphys.Onix1.AnalogInputDataFrame> of an <xref:OpenEphys.Onix1.AnalogInput> node.

The WaveformScope can't tell the data's sample rate, units, or limits, so you give them in its
[input properties](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#input-properties).
The workflows below set them for ONIX data. Copy the workflow for your data into the Bonsai editor
with the clipboard icon at its top right.

# [Ephys data](#tab/ephys)

This workflow shows the amplifier data of a headstage-64's RHD2164:

::: workflow
![Workflow that acquires from the RHD2164 of a headstage-64 and shows it in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope.bonsai)
:::

<div class="side-by-side wide-text">
<div>

The RHD2164 samples its 64 channels at 30 kHz, the default **SampleRate**, as unsigned 16-bit
integers. The workflow changes these properties of its WaveformScope from their defaults:

1. **Scale** is 0.195 and **Offset** is 32768, which convert the RHD2164's samples to microvolts.
1. **HistorySize** is 220 MB, which holds about 30 s of 64 channels at 30 kHz.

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
its amplifier's DC offset, so it's drawn above or below the middle of its row. Set **DspCutoff** to
a cutoff frequency to center every channel.

# [Analog data](#tab/analog)

This workflow shows the analog inputs of the [ONIX breakout board](xref:breakout_analog-io):

::: workflow
![Workflow that acquires from the analog inputs of the breakout board and shows them in a WaveformScope](../../workflows/tutorials/view-ephys-data/waveform-scope-analog.bonsai)
:::

<div class="side-by-side wide-text">
<div>

The breakout board samples its 12 analog channels at 100 kHz. The `AnalogInput` node's `DataType`
is set to `Volts`, so it converts each sample to volts using each channel's input range. The
workflow changes these properties of its WaveformScope from their defaults:

1. **SampleRate** is 100000.
1. **SaturationLow** and **SaturationHigh** are −9.9 and 9.9, just inside each input's ±10 V range.
   Samples in volts are floating-point numbers, so the WaveformScope only warns of clipping at
   limits you set. The largest positive sample falls just short of 10 V, so a limit of 10 would
   never be reached. If you narrow an input's range to ±5 V or ±2.5 V, with **InputRange0** to
   **InputRange11** in the `ConfigureBreakoutBoard` node's `AnalogIO` settings, set these limits
   just inside the new range.
1. **HistorySize** is 138 MB, which holds about 30 s of 12 channels at 100 kHz.
1. **RangeAmplitude** is 20, so each row spans the full ±10 V input range. The default of 500 suits
   ephys data in microvolts, but would draw signals in volts as flat lines.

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
> Unlike ProbeScope, WaveformScope has no filters of its own. To view filtered data, place a filter
> node, such as a <xref:Bonsai.Dsp.Butterworth>, before the WaveformScope.

[Start the workflow](xref:workflow-editor#starting-the-workflow), then double-click the
WaveformScope node to open its window.

^^^
![The WaveformScope window showing 64 channels of ephys data](../../images/tutorials/view-ephys-data/waveform-scope-plain.png)
^^^ The WaveformScope window, showing 64 channels of ephys data at a 1 s timebase, with every channel fitted to the plot.

## Using the WaveformScope

For details on how to use the WaveformScope, visit the
[WaveformScope reference](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html),
which covers:

- [Layout](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#layout)
  and the [control panel](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#control-panel):
  what each part of the window shows, and the controls that set the timebase, range, channel
  height, and colors.
- [Keys and mouse](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#keys-and-mouse)
  and [navigating the plot](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#navigating-the-plot):
  scrolling through the channels, setting their height and range, and zooming in on an event.
- [Pausing and the record bar](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#pause-and-the-record-bar):
  holding the display still and moving back through the last seconds of signal, while acquisition
  carries on.
- [Expanded channel](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#expanded-channel):
  studying one channel on its own, with an amplitude axis, and stepping through its neighbors to
  follow a spike.
- [Heatmap](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#heatmap):
  drawing each channel as a row of color to see which channels are active and when, and raising
  the threshold to turn it into a raster plot of the spiking.
- [Cursors](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#cursors):
  measuring times, amplitudes, and frequencies on the selected channel.
- [Clipping](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html#clipping):
  the warning that a channel's signal has reached the limits of the hardware.
