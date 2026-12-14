---
uid: np2e_np2
title: NeuropixelsV2e Headstage Neuropixels 2.0 Probe(s)
hardware: NeuropixelsV2e Headstage
---

> [!NOTE] 
> The NeuropixelsV2eBeta Headstage functions nearly identically to the NeuropixelsV2e Headstage. Simply replace
> `NeuropixelsV2eData` with `NeuropixelsV2eBetaData` and set its `DeviceName` property to
> "HeadstageNeuropixelsV2eBeta/NeuropixelsV2A" or "HeadstageNeuropixelsV2eBeta/NeuropixelsV2B". The
> NeuropixelsV2eBeta Headstage example workflow displays each probe's data by converting it to microvolts with
> <xref:OpenEphys.Onix1.NeuropixelsV2Scale> and passing it to a `WaveformScope`, because `NeuropixelsV2ProbeScope`
> only accepts data from the NeuropixelsV2e Headstage.

The following excerpt from the NeuropixelsV2e Headstage [example workflow](xref:np2e_workflow) demonstrates Neuropixels 2.0 probe
functionality by streaming, displaying, and saving Neuropixels 2.0 probe data. The second chain is disabled by default, assuming
that only one probe is connected to the headstage. If two probes are connected, the second `NeuropixelsV2eData` chain
can be enabled to stream data from both probes simultaneously. To enable, select all nodes in the disabled chain and
press <kbd>Ctrl + Shift + D</kbd>, or click `Enable` right-clicking the selected nodes.

::: workflow
![/workflows/hardware/np2e/np2.bonsai workflow](../../../workflows/hardware/np2e/np2.bonsai)
:::

The <xref:OpenEphys.Onix1.NeuropixelsV2eData> operator generates a sequence of
[NeuropixelsV2DataFrames](xref:OpenEphys.Onix1.NeuropixelsV2DataFrame) using the following
properties settings:
- `BufferSize` is set to 30. Therefore, each frame will contain a [1 x 30 sample] `Clock` vector and a [384 channel x 30
  sample] `AmplifierData` matrix. The Neuropixels 2.0 probe samples at 30 kHz per channel so this corresponds to 1 ms of
  data.
- `DeviceName` is set to "HeadstageNeuropixelsV2e/NeuropixelsV2A". This links the `NeuropixelsV2eData` operator to the
  probe connected to port A of the headstage. In the second chain, `DeviceName` is set to
  "HeadstageNeuropixelsV2e/NeuropixelsV2B", which links it to the probe connected to port B.

The <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> operator saves each `NeuropixelsV2DataFrame` to a file with
the following format: `np2-a_<filecount>.arrow` (or `np2-b_<filecount>.arrow` for the second chain). Channels are saved in channel number order (i.e., from 0 to 383).

The `NeuropixelsV2ProbeScope` node displays the probe's data beside a schematic of the probe while the workflow is
running. Its `DeviceName` property is left empty because it uses the device of the `NeuropixelsV2eData` operator
connected to it. [Data Visualization](xref:visualize-data#use-dedicated-visualizer-nodes) introduces this node, and
[Viewing Neuropixels Data](xref:view-neuropixels-data) explains how to use it.

^^^
![A NeuropixelsV2ProbeScope showing every channel as a heatmap, with the probe colored by spike rate](../../../images/tutorials/view-neuropixels-data/hero.png)
^^^ A `NeuropixelsV2ProbeScope` showing the spike band of a recording from mouse hippocampus as a heatmap, with threshold crossings detected and each electrode on the probe colored by its channel's spike rate. Data from [DANDI:001470](https://dandiarchive.org/dandiset/001470/draft) (Mohapatra, Leaman, Janssen, Baker, and van der Meer, CC BY 4.0).

[!INCLUDE [visualizer-package](../../../includes/visualizer-package.md)]
