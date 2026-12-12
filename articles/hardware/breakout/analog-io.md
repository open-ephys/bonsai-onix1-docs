---
uid: breakout_analog-io
title: Breakout Board Analog IO
device: analog io
---

The following excerpt from the Breakout Board [example workflow](xref:breakout_workflow) demonstrates analog
IO functionality by computing a ~1Hz sawtooth pattern, outputting it to the analog IO port, and
reading it back from the analog IO port. It also saves analog input data.

::: workflow
![/workflows/hardware/breakout/analog-io.bonsai workflow](../../../workflows/hardware/breakout/analog-io.bonsai)
:::

## Analog outputs
:::workflow
![/workflows/hardware/breakout/analog-outputs.bonsai workflow](../../../workflows/hardware/breakout/analog-outputs.bonsai)
:::

The `RampGenerator` operator generates a sequence of single precision floating point values which
comprises a ~1Hz sawtooth waveform from -10 to 10. The <xref:OpenEphys.Onix1.AnalogOutput> updates the
analog output port upon receiving a value in the upstream sequence. In the Breakout Board example
workflow:

- The `AnalogOutput`'s `DeviceName` property is set to "BreakoutBoard/AnalogIO". This links the
  `AnalogOutput` operator to the corresponding configuration operator. 
- The `AnalogOutput`'s `DataType` property is set to "Volts". The `RampGenerator` operator computes
  a sawtooth pattern that consists floats in units of volts, so `AnalogOutput` must be set
  to "Volts" to accept this input. Of course, the `RampGenerator` could be used to produce a
  sequence of signed 16-bit DAC codes. In that case, `DataType` property would be set to "S16".

Although a voltage ramp is sent to all the channels, only channel 0 was selected to be a output, so
this is the only channel that will be affected. If other channels are configured as output (see
<xref:breakout_configuration>), they will also ramp their voltage. The `RampGenerator` is a
[GroupWorkflow](https://bonsai-rx.org/docs/articles/editor.html#workflow) that contains multiple
Bonsai operators. Examine `RampGenerator`'s internals by pressing <kbd>Ctrl</kbd> + <kbd>Enter</kbd>
when the node is selected:

:::workflow
![/workflows/hardware/breakout/ramp-generator.bonsai workflow](../../../workflows/hardware/breakout/ramp-generator.bonsai)
:::

> [!Tip]
> To understand how the <code>RampGenerator</code> works, double click each
> node in the workflow while it's running to visualize how data is transformed
> as it flows through each operator. Additionally, the <kbd>F1</kbd> key can be
> pressed while a node is selected to bring up its documentation.
> <figure>
>   <video width="100%" loop="true" controls="true"><source src="../../../images/hardware/breakout/analog-io.mp4" type="video/mp4"/></video>
>   <figcaption>
>     This video shows how to examine the data flowing through
>     different elements of the workflow as it operates. The "AnalogOutput" window
>     shows the values that are being used by the <code>AnalogOutput</code>
>     operator to update the analog IO port. 12 signals are produced, one for each
>     channel.  However, only analog channel 0 is actually updated because it's
>     the only channel configured as output by the <code>BreakoutBoard</code>
>     operator. The "AnalogData" window shows the voltages at the various pins of
>     the analog IO port. They are being read by the ADCs on the breakout
>     board and produced in Bonsai by the <code>AnalogInput</code> operator. This
>     confirms that only analog channel 0 is outputting the sawtooth waveform.
>   </figcaption>
> </figure>

## Analog inputs
Analog input data is recorded from all analog IO channels, regardless of each channels'
<code>AnalogIO</code> setting. Because analog inputs and outputs share pins on the breakout board,
this enables a loopback of signals from the analog output through the analog input so that a copy of
the output signal being sent to external hardware can be saved automatically. The example workflow
does exactly this on analog IO channel 0.

:::workflow
![/workflows/hardware/breakout/analog-inputs.bonsai workflow](../../../workflows/hardware/breakout/analog-inputs.bonsai)
:::

The <xref:OpenEphys.Onix1.AnalogInput> operator receives a sequence of
[AnalogInputDataFrames](xref:OpenEphys.Onix1.AnalogInputDataFrame) with the following properties
settings:

- `BufferSize` is set to 100. Therefore, each frame will contain a 100-element
  `Clock` vector and a 12-channel x 100-sample `AnalogData` matrix. The analog inputs are sampled at
  100 kHz per channel so this corresponds to 1 ms of data. That's lower than the minimal latency
  introduced by the `BlockReadSize` setting. Therefore, the chosen value for  `BufferSize` will not
  impose a significant effect on processing latency. The buffer will be filled essentially every
  time hardware is accessed and propagated instantly.
- `DataType` is set to `Volts`. This means that samples will be represented as
  units of voltage in a single-precision floating point type.
- `DeviceName` is set to "BreakoutBoard/AnalogIO". This links the `AnalogInput`
  operator to the corresponding configuration operator. 

The <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> operator saves each
`AnalogInputDataFrame` to a file with the following format: `analog-input_<filecount>.arrow`. This
includes the `Clock` and `AnalogData` members, which contain the
<xref:OpenEphys.Onix1.ContextTask.AcquisitionClockHz>-based sample times and analog sample values,
respectively. The `AnalogData` member is also selected by a
[MemberSelector](xref:Bonsai.Expressions.MemberSelectorBuilder) operator and passed to a
`WaveformScope` node, which is a sink node designed specifically for visualizing ephys and analog
data. In this case, it displays all 12 analog input channels while the workflow is running. Its
properties are set to display the analog input samples in volts:
- `SampleRate` is set to 100000, the rate at which each channel is sampled.
- `Scale` is set to 1 and `Offset` is set to 0 because the `AnalogInput` operator's `DataType` is
  set to `Volts`, so samples are already in volts.
- `RangeAmplitude` is set to 20 to span the ±10 V input range.
- `SaturationLow` and `SaturationHigh` are set to -9.9 and 9.9, just inside the input range, so
  that the `WaveformScope` warns when a channel clips.
- `HistorySize` is set to 138 MB, which holds about 30 s of 12 channels at 100 kHz.

To learn more:

- <xref:visualize-data> introduces the concept of visualizers more broadly.
- <xref:view-ephys-data> explains how to use `WaveformScope` specifically.

[!INCLUDE [data-writing](../../../includes/data-writing.md)]

> [!Tip]
> The easiest way to add a `MemberSelector` to the output of an operator is to right-click the node and hover over
> `Output` in the resulting context menu to examine the output type. A <code>MemberSelector</code> can be added by
> left-clicking the desired expanded property of the `Output` type.
>
> ^^^
> ![Add a MemberSelector](../../../images/hardware/breakout/add-member-selector.gif){width=600px}
> ^^^ Adding a `MemberSelector` from the `Output` option of a node's context menu.

