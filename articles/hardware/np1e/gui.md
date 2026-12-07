---
uid: np1e_gui
title: NeuropixelsV1e Probe Configuration
---

^^^
![The NeuropixelsV1e configuration GUI](../../../images/tutorials/neuropixels-configuration/np1-hero.png)
^^^ The NeuropixelsV1e configuration GUI, with the enabled electrodes at the top of the probe's first bank.

The `HeadstageNeuropixelsV1e` node has a configuration GUI that can be accessed by double-clicking the node while the
workflow isn't running. The workflow won't start until the probe has:

- A ProbeInterface file, which defines the electrodes to record from. In the `NeuropixelsV1` tab, choose the probe's
  model from **New**, then click **Save** and choose where to save the file.
- Its gain and ADC calibration files. Under **Gain Calibration File** and **ADC Calibration File**, click **Open...**
  and choose the files named with the probe's serial number.

Then click **OK**, and save the workflow.

> [!NOTE]
> You can start the workflow without the calibration files by setting the `ValidationLevel` property of the
> `CreateContext` node to `Permissive`. The workflow then runs with a warning because the data isn't calibrated.
> Instead, it's better to set the calibration files now so you don't accidentally run the workflow and record
> uncalibrated Neuropixels data.

The configuration GUI provides additional features such as:

- scanning for connected probes
- setting the probe's gains, reference and spike-band filter
- surveying the electrodes for activity
- selecting and pinning electrodes to record from

Refer to the [Configuring Neuropixels Probes](xref:neuropixels-configuration) tutorial for more details.
