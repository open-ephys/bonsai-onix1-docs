---
uid: np1e_configuration
title: NeuropixelsV1e Headstage Configuration
hardware: NeuropixelsV1e Headstage
configuration: true
operator: ConfigureHeadstageNeuropixelsV1e
dataRate: 20.6
timeUntilFullBuffer: 400 μs
blockReadSize: 8192
workflowLocation: overview
---

## Configuring the NeuropixelsV1e Headstage
The `HeadstageNeuropixelsV1e` operator is used to configure the Neuropixels V1e Headstage; this can enable streaming of electrophysiology data from a Neuropixels 1.0 probe and orientation data from a Bno055 IMU. This is accomplished in the example workflow by leaving all of the `HeadstageNeuropixelsV1e` properties set to their default values.

Default values for the headstage are:
- Setting `AP Gain` to 1000x
- Setting `LFP gain` to 50x
- Setting `Spike Filter` to `True`
- Setting `Reference` to *External*
- Setting `Invert Polarity` to `True`

> [!IMPORTANT]
> The workflow will not run unless gain calibration, ADC calibration, and ProbeInterface files are
> provided. Choose them, and the electrodes to record from, in the headstage's configuration GUI.
> See <xref:np1e_gui>.

[!INCLUDE [timestamp-info](../../../includes/configuration-timestamp.md)]