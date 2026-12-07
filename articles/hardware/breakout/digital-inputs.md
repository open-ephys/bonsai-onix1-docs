---
uid: breakout_digital-inputs
title: Breakout Board Digital Inputs
hardware: true
device: digital inputs
videoCaption: This visualizes digital input data using Bonsai visualizers. The "Buttons" window shows which buttons are being pressed. The "HasFlags" window shows whether or not certain button are being pressed (in the case of the breakout board example workflow, "Triangle" or "X"). These visualizers correspond to actual button presses which are demonstrated by the bottom-right breakout board inset.
---

The following excerpt from the Breakout Board [example workflow](xref:breakout_workflow) demonstrates digital inputs
functionality by responding to button presses and saves digital inputs data.

::: workflow
![/workflows/hardware/breakout/digital-inputs.bonsai workflow](../../../workflows/hardware/breakout/digital-inputs.bonsai)
:::

The <xref:OpenEphys.Onix1.DigitalInput> operator generates a sequence of
[DigitalInputDataFrames](xref:OpenEphys.Onix1.DigitalInputDataFrame). In this workflow, digital inputs
are configured to be asynchronous. This means that although the digital inputs
are sampled in hardware at 4 Mhz, data frames are only emitted when the port
status changes (i.e., when a pin, button, or switch is toggled). Digital inputs
can also be
[configured](xref:OpenEphys.Onix1.ConfigureBreakoutBoard#OpenEphys_Onix1_ConfigureBreakoutBoard_DigitalIO)
to be sampled at regular intervals. The digital input ports on the Breakout
Board use 3.3V logic levels but are also 5V tolerant. In the Breakout
Board example workflow, the `DigitalInput`'s `DeviceName` property is set to
"BreakoutBoard/DigitalInput". This links the `DigitalInput` operator to the
corresponding configuration operator.

The <xref:OpenEphys.Onix1.DataFrameWriter.DataFrameWriter> operator saves each
`DigitalInputDataFrame` to a file with the following format:
`digital-input_<filecount>.arrow`. This includes the `Clock`, `DigitalInputs`,
and `Buttons` members, which contain the
<xref:OpenEphys.Onix1.ContextTask.AcquisitionClockHz>-based sample times,
digital port status, and buttons' status, respectively.

[!INCLUDE [data-writing](../../../includes/data-writing.md)]

The `DigitalInputs` and `Buttons` members are also each selected by a
[MemberSelector](xref:Bonsai.Expressions.MemberSelectorBuilder) operator so that
digital data can be processed downstream. The selected `DigitalInputs` and
`Buttons` members are both enumerator types:
<xref:OpenEphys.Onix1.DigitalPortState> and
<xref:OpenEphys.Onix1.BreakoutButtonState>, respectively. Enumerators assign
names to values. When `DigitalPortState` or `BreakoutButtonState` is connected
to a `HasFlags` operator, these names appear in the `HasFlags`'s `Value`
property's dropdown menu. In this case, the values that these names represent
correspond to bit positions of the breakout board's digital ports. In this
workflow, the top `HasFlags` operator checks if `Pin0` is `True`, and the bottom
`HasFlags` operator checks if `Triangle` or `X` are `True`.