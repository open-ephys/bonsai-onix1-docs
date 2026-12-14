---
uid: breakout_analog-io
title: Analog IO
device: analog io
---

The following excerpt from the Breakout Board [example workflow](xref:breakout_workflow) demonstrates analog
IO functionality by generating a different periodic signal on each of the 12 analog IO channels, outputting them
to the analog IO port, and reading them back from the analog IO port. It also saves analog input data.

::: workflow
![/workflows/hardware/breakout/analog-io.bonsai workflow](../../../workflows/hardware/breakout/analog-io.bonsai)
:::

## Analog outputs
:::workflow
![/workflows/hardware/breakout/analog-outputs.bonsai workflow](../../../workflows/hardware/breakout/analog-outputs.bonsai)
:::

The <xref:OpenEphys.Onix1.AnalogOutput> operator updates the analog outputs each time it receives a
12-element array, one value per channel. In the example workflow, these values are computed entirely
in software: the `Signal Generator` computes one array for each frame emitted by the
<xref:OpenEphys.Onix1.HeartbeatData> operator. Because the computer is in the loop, the signals can be
replaced by any computation Bonsai can perform, including computations that respond to incoming data.

The breakout board's [heartbeat](xref:breakout_heartbeat) is a convenient source of update events. It
produces frames at the rate set by the `ConfigureBreakoutBoard`'s `Heartbeat BeatsPerSecond` property,
1000 per second in the example workflow (see [Breakout Board configuration](xref:breakout_configuration)). Each frame carries a
`Clock` member, the acquisition clock counter value at which it was produced, so every update knows
the exact hardware time. Computing the outputs from this time makes them a function of acquisition
time:

- Their frequencies are exact and do not drift relative to recorded data, as they would if a software
  timer such as <xref:Bonsai.Reactive.Timer> triggered the updates.
- Changing `BeatsPerSecond` changes how often the outputs are updated, not the signals themselves.
- The value sent at any update can be recomputed from that update's `Clock` value.

Every data frame in the `OpenEphys.Onix1` library carries the same `Clock` member (buffered frames
carry one value per sample), so the same approach works with other inputs. For example, frames of
ephys data can trigger the updates in place of the heartbeat. Each update reaches the hardware
shortly after the frame that triggered it, once software has read the frame and computed the new
values (see <xref:tune-readsize>).

Converting `Clock` to seconds requires the acquisition clock rate,
<xref:OpenEphys.Onix1.ContextTask.AcquisitionClockHz>, which the example workflow stores in a
[BehaviorSubject](xref:Bonsai.Reactive.BehaviorSubject) named `AcquisitionClockHz` (see
[Breakout Board configuration](xref:breakout_configuration)). A [SubscribeSubject](xref:Bonsai.Expressions.SubscribeSubject) operator
passes the rate to the `Analog Output` group, a [SelectMany](xref:Bonsai.Reactive.SelectMany) operator
that starts the operators inside it when the rate arrives. Examine its internals by pressing
<kbd>Ctrl</kbd> + <kbd>Enter</kbd> when the node is selected:

:::workflow
![/workflows/hardware/breakout/analog-output-group.bonsai workflow](../../../workflows/hardware/breakout/analog-output-group.bonsai)
:::

The <xref:Bonsai.Reactive.WithLatestFrom> operator pairs each heartbeat frame with the clock rate, and
the `Time (s)` `ExpressionTransform` operator converts the frame's `Clock` to seconds,
`Convert.ToDouble(it.Item1.Clock) / it.Item2`.

> [!NOTE]
> Data IO operators such as `HeartbeatData` and `AnalogOutput` look up their device when they start,
> and the breakout board's devices exist only after `StartAcquisition` has received the `ContextTask`.
> The `AcquisitionClockHz` subject's branch is connected after the `StartAcquisition` branch, so
> operators inside the `SelectMany` group start after the devices exist. Connected to the subject
> outside of a `SelectMany` group, they would start too early and the workflow would stop with a
> "No device with the specified name" error.

In the example workflow:

- The `HeartbeatData`'s `DeviceName` property is set to "BreakoutBoard/PersistentHeartbeat", and the
  `AnalogOutput`'s `DeviceName` property is set to "BreakoutBoard/AnalogIO". These link each operator
  to the corresponding configuration operator.
- The `AnalogOutput`'s `DataType` property is set to "Volts", because the `Signal Generator` produces
  single-precision floating point values in volts. With `DataType` set to "S16", `AnalogOutput` instead
  expects signed 16-bit DAC codes.

All 12 analog IO channels are configured as outputs (see [Breakout Board configuration](xref:breakout_configuration)); a channel
configured as an input ignores the values sent to it. The `Signal Generator` is a
[GroupWorkflow](https://bonsai-rx.org/docs/articles/editor.html#workflow). Examine its internals in the
same way:

:::workflow
![/workflows/hardware/breakout/signal-generator.bonsai workflow](../../../workflows/hardware/breakout/signal-generator.bonsai)
:::

Each time value is passed to 12 `ExpressionTransform` operators, one per channel and each named after
its channel, waveform, and frequency. Each computes its channel's value in volts from the time `it` in
seconds. All 12 signals have an amplitude of 5 V, inside the ±10 V output range:

| Channels | Waveform | Expression for frequency `f` |
|---|---|---|
| 0, 4, 8 | Sine | `5.0 * Math.Sin(2 * Math.PI * f * it)` |
| 1, 5, 9 | Square | `5.0 * Math.Sign(Math.Sin(2 * Math.PI * f * it))` |
| 2, 6, 10 | Triangular | `10.0 / Math.PI * Math.Asin(Math.Sin(2 * Math.PI * f * it))` |
| 3, 7, 11 | Sawtooth | `10.0 * (f * it - Math.Floor(f * it + 0.5))` |

Channels 0–3 use 1 Hz, channels 4–7 use 2 Hz, and channels 8–11 use 5 Hz. Each expression is wrapped
in `Convert.ToSingle` so that every channel produces a single-precision floating point value. The
<xref:Bonsai.Reactive.Zip> operator waits until every channel has a value and combines the values
into a list in channel order, and the <xref:Bonsai.Dsp.ConvertToArray> operator converts the list into
the 12-element array that `AnalogOutput` expects.

[!INCLUDE [expression-scripting-package](../../../includes/expression-scripting-package.md)]

> [!Tip]
> To see how the `Signal Generator` works, double-click each node while the workflow is running to
> visualize the data flowing through it. Press <kbd>F1</kbd> with a node selected to open its
> documentation.

## Analog inputs
Analog input data is recorded from all analog IO channels, regardless of each channels'
<code>AnalogIO</code> setting. Because analog inputs and outputs share pins on the breakout board,
this enables a loopback of signals from the analog output through the analog input so that a copy of
the output signal being sent to external hardware can be saved automatically. The example workflow
does exactly this: all 12 channels are configured as outputs, so the analog inputs record a copy of every
generated signal.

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
- `Scale` and `Offset` are left at their defaults of 1 and 0 because the `AnalogInput` operator's
  `DataType` is set to `Volts`, so samples are already in volts.
- `RangeAmplitude` is set to 25, so each channel's row holds the ±10 V input range with space
  between neighboring channels.
- `RangeHeatmap` is set to 10, so that the heatmap's colors are brightest at ±10 V.
- `Palette` is set to `Glasbey`, which gives neighboring channels distinct colors.
- `Timebase` is set to 10, so the display spans 10 s.
- `FitChannels` is set to `True`, so all 12 channels fit in the display's height.
- `HistorySize` is set to 138 MB, which holds about 30 s of 12 channels at 100 kHz.

^^^
![A WaveformScope showing the 12 generated signals recorded through the analog inputs](../../../images/hardware/breakout/analog-io.webp)
^^^ The `WaveformScope` displaying the analog inputs while the example workflow runs. Each channel shows its generated signal, recorded through the loopback: rows of sine, square, triangular, and sawtooth waves at 1, 2, and 5 Hz.

To learn more:

- <xref:visualize-data> introduces the concept of visualizers more broadly.
- <xref:view-ephys-data> explains how to use `WaveformScope` specifically.

[!INCLUDE [visualizer-package](../../../includes/visualizer-package.md)]
