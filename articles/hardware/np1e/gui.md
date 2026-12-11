---
uid: np1e_gui
title: NeuropixelsV1e Probe Configuration
---

^^^
![The NeuropixelsV1e configuration GUI](../../../images/tutorials/neuropixels-configuration/np1-hero.png)
^^^ The NeuropixelsV1e configuration GUI, with the enabled electrodes at the top of the probe's first bank.

> [!TIP]
> This page covers the minimum setup to start the workflow. The
> [Configuring Neuropixels Probes](xref:neuropixels-configuration) tutorial describes the configuration GUI in
> full: scanning for connected probes, setting the probe's gains, reference and spike-band filter, surveying the
> electrodes for activity, and selecting and pinning electrodes to record from.

The `HeadstageNeuropixelsV1e` node has a configuration GUI that can be accessed by double-clicking the node while the
workflow isn't running. The workflow won't start until the probe has:

- A ProbeInterface file, which defines the electrodes to record from. In the `NeuropixelsV1` tab, choose the probe's
  model from **New**, then click **Save** and choose where to save the file.
- Its gain and ADC calibration files. Under **Gain Calibration File** and **ADC Calibration File**, click **Open...**
  and choose the files named with the probe's serial number.

Then click **OK**, and save the workflow.
