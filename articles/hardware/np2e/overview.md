---
uid: np2e
title: NeuropixelsV2e Headstage
---

These are the devices available on the NeuropixelsV2e Headstage:

- Supports up to two [IMEC Neuropixels 2.0 probes](xref:np2e_np2):
    - Either 1x or 4x silicon shanks with a 70 x 24 µm cross-section.
    - 1280 electrodes low-impedance TiN electrodes per shank (5120 total for quad-shank probes).
    - 384 parallel, full-band (AP, LFP), low-noise recording channels.
        - Bandwidth of 0.3-10 kHz, sampled at 30 kHz
- [Bno055](xref:np2e_bno055): 9-axis IMU for real-time, 3D orientation tracking sampled up to ~100 Hz for easy automated commutation with Open Ephys commutators.

^^^
![Image of the NeuropixelsV2e Headstage with a Neuropixels 2.0 probe attached](../../../images/hardware/np2e/headstage-np2e.webp){.center width=700px}
^^^ The NeuropixelsV2e Headstage with two quad-shank Neuropixels 2.0 probes attached.

The following pages in the NeuropixelsV2e Headstage Guide provide an example workflow, a breakdown
of its components, and a Python script for loading data.

> [!NOTE]
> The NeuropixelsV2eBeta Headstage functions nearly identically to the NeuropixelsV2e Headstage.
> Follow the pages in the NeuropixelsV2e Headstage Guide to learn how to use it.

> [!TIP]
> Visit the [NeuropixelsV2e Headstage Hardware Guide](https://open-ephys.github.io/onix-docs/Hardware%20Guide/Headstages/headstage-neuropix-2e.html) to learn more about the hardware such as weight, dimensions, and proper power voltages.
