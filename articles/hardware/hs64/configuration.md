---
uid: hs64_configuration
title: Headstage 64 Configuration
hardware: Headstage 64
configuration: true
operator: ConfigureHeadstage64
dataRate: 4.1
timeUntilFullBuffer: 1000 μs
blockReadSize: 4096
---

## Configuring the Breakout Board and Headstage 64

The `ConfigureBreakoutBoard` operator configures the Onix Breakout Board. In the
Headstage 64 example tutorial, it is configured to enable digital inputs to
serve as a trigger for the Headstage 64's electrical and optical stimulation and
to enable monitoring of the percentage of memory occupied. This is accomplished
by leaving all of the `ConfigureBreakoutBoard` properties set to their default
values except its `Memory Monitor` `Enable` property is set to `True`. 

The `ConfigureHeadstage64` operator is used to configure the Headstage 64. In
the Headstage 64 example tutorial, it is configured to enable streaming of
electrophysiology data from a Rhd2164 amplifier, orientation data from the
on-board Bno055 IMU, and position data from the Ts4231. This is accomplished in
the Headstage 64 example workflow by leaving all of the `ConfigureHeadstage64`
properties set to their default values except the `Rhd2164` `DspCutoff`
property, which is set to `Dsp146mHz`. This enables the Rhd2164's digital
high-pass filter at its lowest cutoff frequency, 0.146 Hz, which removes each
channel's DC offset so that all signals are centered at zero.

You can modify the stimuli waveforms by double-clicking the
`ConfigureHeadstage64` node while the workflow is stopped.

[!INCLUDE [timestamp-info](../../../includes/configuration-timestamp.md)]