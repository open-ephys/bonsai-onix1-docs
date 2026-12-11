---
uid: np2e_gui
title: NeuropixelsV2e Probe Configuration
---

^^^
![The NeuropixelsV2e configuration GUI after an electrode survey](../../../images/tutorials/neuropixels-configuration/np2-hero.png)
^^^ The NeuropixelsV2e configuration GUI after an electrode survey of a recording from mouse hippocampus.

> [!TIP]
> This page covers the minimum setup to start the workflow. The
> [Configuring Neuropixels Probes](xref:neuropixels-configuration) tutorial describes the configuration GUI in
> full: scanning for connected probes, setting the probe reference, surveying the electrodes for activity, and
> selecting and pinning electrodes to record from.

The `HeadstageNeuropixelsV2e` node has a configuration GUI that can be accessed by double-clicking the node while the
workflow isn't running. The workflow won't start until each enabled probe has:

- A ProbeInterface file, which defines the electrodes to record from. In the probe's tab (`NeuropixelsV2A` or
  `NeuropixelsV2B`), choose the probe's model from **New**, then click **Save** and choose where to save the file.
- Its gain calibration file. Under **Gain Calibration File**, click **Open...** and choose the file named with the
  probe's serial number.

If only one probe is connected, uncheck the other under **Enabled probes**. Then click **OK**, and save the workflow.

The `HeadstageNeuropixelsV2eBeta` node has the same GUI, but you must manually acquire a ProbeInterface file for your
probe.
