---
uid: rhs2116_record
title: Rhs2116 Electrophysiology Data
---

The following excerpt from the HeadstageRhs2116 [example workflow](xref:rhs2116_workflow)
demonstrates the Rhs2116 recording functionality by streaming and saving data
from the two Rhs2116 chips on the headstage.

::: workflow
![/workflows/hardware/rhs2116/rhs2116-record.bonsai workflow](../../../workflows/hardware/rhs2116/rhs2116-record.bonsai)
:::

The headstage has two 16-channel Rhs2116 chips. The FPGA samples them in sync, so the
software treats them as a single 32-channel device, `Rhs2116Pair`. The
<xref:OpenEphys.Onix1.Rhs2116PairData> operator generates a sequence of
[Rhs2116PairDataFrames](xref:OpenEphys.Onix1.Rhs2116PairDataFrame), each holding samples from
both chips, using the following settings:
- The BufferSize property is set to 30. Each `Rhs2116PairDataFrame` will contain a
  [1 x 30 sample] Clock vector, a [32 channel x 30 sample]
  [AmplifierData](xref:OpenEphys.Onix1.Rhs2116PairDataFrame.AmplifierData) matrix,
  a [32 channel x 30 sample] [DCData](xref:OpenEphys.Onix1.Rhs2116PairDataFrame.DCData) matrix, and [1 channel x 30 sample] recovery
  mask vector. This corresponds to 1 ms of data per data frame.
- The DeviceName property is set to "HeadstageRhs2116/Rhs2116Pair", which selects that
  device.

The <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> operator saves each
<xref:OpenEphys.Onix1.Rhs2116PairDataFrame>, including its Clock, AmplifierData, DCData, and
RecoveryMask members, to a file with the following format: `rhs2116pair_<filecount>.arrow`.

The AmplifierData and DCData members are each selected by a
[MemberSelector](xref:Bonsai.Expressions.MemberSelectorBuilder) operator and passed to a
`WaveformScope` node, which displays all 32 channels while the workflow is running. Both have
`SampleRate` set to 30193, the rate at which each channel is sampled, and `HistorySize` set to
111 MB, which holds about 30 s of 32 channels at that rate. The other properties are set for each
signal:
- AmplifierData: `Offset` is set to 32768 and `Scale` to 0.195, so that each displayed value is
  (sample - 32768) × 0.195 µV. `Timebase` is set to 0.1 s.
- DCData: `Offset` is set to 512 and `Scale` to -19.23, so that each displayed value is
  (sample - 512) × -19.23 mV. `RangeAmplitude` is set to 2500 mV and `Timebase` to 10 s, to follow
  the slow electrode voltages.

The screenshots below were taken with a test signal generator playing recorded spikes to every
input, each through a 100 kΩ resistor that stands in for an extracellular electrode. Meanwhile, the
[stimulus sequence](xref:rhs2116_stimulate) delivered a biphasic pulse of 10 µA and 100 µs per
phase to each channel in turn, 100 ms apart.

^^^
![The AmplifierData WaveformScope showing spikes on all 32 channels, with a stimulus artifact that moves from channel 0 to channel 31](../../../images/hardware/rhs2116/10uA-100k-100usec-per-phase_amplifier-data.png)
^^^ The AmplifierData `WaveformScope`, with `Timebase` set to 5 s. Each pulse leaves an artifact on the stimulated channel and its neighbors.

^^^
![The DCData WaveformScope showing a brief pulse on each of the 32 channels in turn](../../../images/hardware/rhs2116/10uA-100k-100usec-per-phase_dc.png)
^^^ The DCData `WaveformScope`, with `Timebase` set to 5 s. Each channel's electrode voltage jumps briefly when that channel is stimulated.

[Data Visualization](xref:visualize-data#use-dedicated-visualizer-nodes) introduces this node, and
[Viewing Ephys and Analog Data](xref:view-ephys-data) explains how to use it.

> [!TIP]
> For more details about configuring the Rhs2116 and its data, read the
> [datasheet](https://intantech.com/files/Intan_RHS2116_datasheet.pdf).
