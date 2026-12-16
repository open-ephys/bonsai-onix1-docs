---
uid: rhs2116_stimulate
title: Rhs2116 Stimulation
---

The following excerpt from the HeadstageRhs2116 [example workflow](xref:rhs2116_workflow) demonstrates the Rhs2116
stimulation functionality by using button presses on the breakout board to trigger multichannel stimulation sequences on the headstage.

::: workflow
![/workflows/hardware/rhs2116/rhs2116-stimulate.bonsai workflow](../../../workflows/hardware/rhs2116/rhs2116-stimulate.bonsai)
:::

The <xref:OpenEphys.Onix1.DigitalInput> operator generates a sequence of
[DigitalInputDataFrames](xref:OpenEphys.Onix1.DigitalInputDataFrame). Although the digital inputs
are sampled at 4 MHz, these data frames are only emitted when the port status changes (i.e., when a
pin, button, or switch is toggled). In the example workflow, the `DigitalInput`'s DeviceName
property is set to "BreakoutBoard/DigitalIO". This links the `DigitalInput` operator to the
Breakout Board's digital inputs. 

<xref:OpenEphys.Onix1.BreakoutButtonState> is selected from the `DigitalInputDataFrame`. It is an
enumerator with values that correspond to bit positions of the breakout board's digital port.
`Buttons` is passed to a [Condition](xref:Bonsai.Reactive.Condition) operator. Examine its
internals by pressing <kbd>Ctrl</kbd> + <kbd>Enter</kbd> when the node is selected: it contains a
`HasFlag` operator. Because `HasFlag`'s Value property is set to "Square", it outputs
"True" when the □ button is pressed. `Condition` passes `BreakoutButtonState` to `Double`
when its internal conditional statement evaluates to true. `Double` emits a value of type
<xref:System.Double> to <xref:OpenEphys.Onix1.Rhs2116StimulusTrigger> anytime it receives an item in
its upstream sequence. 

When `Rhs2116StimulusTrigger` receives a double from the upstream sequence, a stimulus is triggered.
The value of the double determines the duration of a precise hardware delay between triggering and
actually delivering the stimulus in microseconds. If the double is zero, there is no hardware delay and the stimulus sequence is started as soon as the trigger is received. The stimulus
waveform delivered is configured in the [Headstage RHS2116 GUI](xref:rhs2116_gui). If the sequencer
is busy or the stimulator is disarmed when the trigger occurs, stimulus won't be delivered. This can
be checked using the <xref:OpenEphys.Onix1.Rhs2116TriggerData> operator as demonstrated in the
<xref:rhs2116_trigger_data> page.

`Rhs2116StimulusTrigger`'s DeviceName property is set to "HeadstageRhs2116/StimulusTrigger" to link
this operator to the Rhs2116 devices on the Headstage Rhs2116. 

## Stimulation in the recorded data

Stimulation shows up in the data that the headstage records. The screenshots below were taken on
channel 10 during the stimulus sequence, with the setup described in
[Rhs2116 Electrophysiology Data](xref:rhs2116_record): a test signal generator plays recorded
spikes to every input, each through a 100 kΩ resistor that stands in for an extracellular
electrode, and each channel receives a biphasic pulse of 10 µA and 100 µs per phase, 100 ms after
the previous channel.

The [DCData](xref:OpenEphys.Onix1.Rhs2116PairDataFrame.DCData) member records the electrode voltage. During the pulse, channel 10 swings to about
+0.94 V in the anodic phase and −0.9 V in the cathodic phase, close to the 1 V expected from 10 µA
through 100 kΩ.

^^^
![The DCData of channel 10 during a biphasic pulse, positive for 100 µs and then negative for 100 µs](../../../images/hardware/rhs2116/10uA-100k-100usec-per-phase_ch10_dc.png)
^^^ The `DCData` of channel 10 during its pulse, anodic phase first.

The [AmplifierData](xref:OpenEphys.Onix1.Rhs2116PairDataFrame.AmplifierData) member shows the artifact the pulse leaves. In the screenshots below, cursor C1
marks the pulse on channel 10 and cursor C0 marks a spike from the test signal 1.32 ms later. The
pulse drives channel 10 off the display, and the spike is recorded on top of its recovering
baseline. Channel 0 records the same spike but shows no artifact.

<div class="side-by-side">
<div>

^^^
![The AmplifierData of channel 10, with a large artifact at the pulse followed by a spike](../../../images/hardware/rhs2116/stim-on-10_ch10.png)
^^^ Channel 10, the stimulated channel.

</div>
<div>

^^^
![The AmplifierData of channel 0 at the same time, with the spike but no artifact](../../../images/hardware/rhs2116/stim-on-10_ch0.png)
^^^ Channel 0, at the same time.

</div>
</div>

Stimulating neighboring channels also affects channel 10. Over 0.3 s, channels 9, 10, and 11 are
stimulated in turn, and each pulse leaves an artifact and a shift in the baseline of channel 10.
The spikes from the test signal continue between them.

^^^
![The AmplifierData of channel 10 over 0.3 s, with artifacts from the pulses on channels 9, 10, and 11](../../../images/hardware/rhs2116/stim-on-09-10-11_ch10.png)
^^^ Channel 10 while channels 9, 10, and 11 are stimulated, 100 ms apart.

> [!TIP] 
> For more details about configuring the Rhs2116 and its stimulation capabilities, read the
> [datasheet](https://intantech.com/files/Intan_RHS2116_datasheet.pdf). 