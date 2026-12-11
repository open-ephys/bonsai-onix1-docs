---
uid: hs64
title: Headstage 64
---

These are the devices available on Headstage 64:

- [Rhd2164](xref:hs64_rhd2164):
    - 64 electrophysiology channels for recording from passive probes (e.g. tetrode, silicon probe, etc.) sampled at 30
      kHz with 16 bit depth
    - Adjustable analog band-pass filter:
      - Lower cutoff configurable from 0.1 Hz to 500 Hz
      - Upper cutoff configurable from 100 Hz to 20 kHz
    - Optional adjustable digital high-pass filter with cutoff configurable from 0.146 Hz to 3.309 kHz
    - Three auxiliary ADC channels sampled at 30 kHz with 16 bit depth
- [Bno055](xref:hs64_bno055): 9-axis IMU for real-time, 3D orientation tracking sampled up to ~100 Hz for easy automated commutation with Open Ephys commutators
- [Ts4231](xref:hs64_ts4231): 3x HTC Vive Lighthouse receivers for real-time, 3D position tracking sampled at 30 Hz per receiver in ideal conditions
- [Electrical Stimulation](xref:hs64_estim): Single current source with ±15V compliance voltage and automatic electrode discharge
    - The stimulation waveform is highly configurable via the <xref:OpenEphys.Onix1.Headstage64ElectricalStimulatorTrigger>'s properties.
- [Optical Stimulation](xref:hs64_ostim): Two current sources with 800mA upper limit
    - The stimulation waveform is highly configurable via the <xref:OpenEphys.Onix1.Headstage64OpticalStimulatorTrigger>'s properties.
- [Gpo Trigger](xref:hs64_gpo-trigger): Trigger an optical or an electrical
  stimulus based on which devices are enabled.

^^^
![Image of the top and bottom of Headstage 64 with call outs naming its components](../../../images/hardware/hs64/headstage-64.webp){.center width=700px}
^^^ Headstage 64. Ephys, 3D position and orientation tracking, and electrical and optical stimulation on one board, connected to the host over a single coaxial cable.

The following pages in the Headstage 64 Guide provide an example workflow, a
breakdown of its components, and a Python script for loading data.

> [!TIP]
> Visit the
> [Headstage 64 Hardware Guide](https://open-ephys.github.io/onix-docs/Hardware%20Guide/Headstages/headstage-64/index.html)
> to learn more about the hardware such as weight, dimensions, and proper power voltages.