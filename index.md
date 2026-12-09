---
uid: index
title: OpenEphys.Onix1
---

<div class="landing">
<div class="landing-text">

`OpenEphys.Onix1` is a [Bonsai](https://bonsai-rx.org/) library for the [ONIX
PCIe Acquisition System](https://open-ephys.org/onix/oeps-9006). It supports:

- Recording from:
  - [Neuropixels](https://www.neuropixels.org/) probes:
    - 1.0 standard: 10 mm shank
    - 1.0 NHP: 10, 25, or 45 mm shank for non-human primates (staggered and linear)
    - 1.0 UHD fixed: dense 384-electrode block (all layouts)
    - 1.0 UHD switchable: dense 6144-electrodes block
    - 2.0 single-shank: single 10 mm shank
    - 2.0 quad-shank: four 10 mm shanks
    - 2.0 beta
  - [UCLA Miniscope V4](https://open-ephys.org/miniscope-v4)
  - Tetrodes, silicon arrays, and EEG/ECoG arrays through the 64-channel
    [Intan RHD2164-based headstage](https://open-ephys.org/onix/oeps-7741) or
    the 32-channel [Intan RHS2116 headstage](https://open-ephys.org/onix/oeps-7746)
  - EMG and breathing (thermistor), recorded alongside a Neuropixels 2.0 probe on
    the hybrid Neuropixels 2.0/Intan RHD2000 headstage
- Electrical stimulation:
  - 32 bidirectional channels through the Intan RHS2116 headstage: every channel
    records continuously and can also deliver stimuli, with ~1 ms artifact recovery
  - Current-controlled stimulator on headstage-64
- Optogenetic stimulation through headstage-64's dual-channel optical stimulator
- Head tracking:
  - 3D orientation from a BNO055 9-axis IMU (on most headstages)
  - 3D position from TS4231 receivers with SteamVR/HTC Vive base stations
- Lab integration through the breakout board:
  - 12 ±10 V analog channels, each configurable as input or output, at 100 kHz
  - 8 digital inputs and 8 digital outputs
  - Hardware-timestamped buttons for manual event logging
- Automatic hardware synchronization across all data streams, and with external
  equipment through a [Harp](https://harp-tech.org/) clock synchronization input
  and a programmable clock output.
- Torque-free commutation of ultra-thin (down to ~0.2 mm diameter) tethers.
- High-performance closed-loop feedback (~100 µs loop times).

</div>
<div class="landing-image">

![An ONIX system running the NeuropixelsV2e example workflow in Bonsai, with a NeuropixelsV2ProbeScope showing live probe data](images/onix-np2e-bonsai.png)

</div>
</div>

<br>
<div class="quick-links">

| [User Guide](xref:getting-started) | [Operator Reference](xref:OpenEphys.Onix1) | <xref:tutorials> | [Hardware Guide](https://open-ephys.github.io/onix-docs/) |
|:----:|:----:|:----:|:----:|
| [![User Guide](images/running.svg){width=150}](xref:getting-started) | [![Operator Reference](images/books.svg){width=150}](xref:OpenEphys.Onix1) | [![Tutorials](images/flask.svg){width=150}](xref:tutorials) |[![Hardware Guide](images/screwdriver.svg){width=150}](https://open-ephys.github.io/onix-docs/)|
| Start here for usage instructions. | Detailed information on library components. | How to make the most of ONIX in Bonsai. | Go to the hardware documentation site. |

</div>
<br>

Bonsai is built on [Reactive Extensions](https://reactivex.io/) (Rx), which
models every data source as an observable sequence of
events. This fits ONIX recordings naturally: a Neuropixels probe, a Miniscope
camera, and a behavioral controller each run at different rates and produce data
asynchronously, and Rx lets you combine, filter, and react to those streams
without writing any threading or buffering code. All ONIX streams share a common
hardware clock, so alignment across devices is automatic. For closed-loop
experiments, the same reactive model lets you compose stimulus delivery directly
from incoming data, with loop times around 100 µs.

Bonsai is actively developed and maintained as an open-source project, with a
growing community of neuroscience labs and an expanding package ecosystem.
`OpenEphys.Onix1` can be used alongside:

- The Open Ephys [acquisition system](https://open-ephys.org/acquisition-system)
- [Arduino boards](https://github.com/bonsai-rx/arduino)
- [National Instruments](https://bonsai-rx.org/daqmx/articles/intro.html) DAQ boards
- Machine-vision cameras ([Flir](https://github.com/bonsai-rx/spinnaker),
  [Basler](https://github.com/bonsai-rx/pylon),
  [Allied Vision](https://github.com/bonsai-rx/vimba),
  [Ximea](https://github.com/bonsai-rx/ximea), and more)
- [Harp](https://harp-tech.org/index.html) behavioral devices
- [Sanworks Bpod](https://sanworks.github.io/Bpod_Wiki/)
- Pose estimation via [DeepLabCut](https://github.com/bonsai-rx/deeplabcut) and
  [SLEAP](https://github.com/bonsai-rx/sleap)
- The [UCLA Miniscope ecosystem](https://open-ephys.github.io/miniscope-docs/index.html)

> [!NOTE]
> ONIX can also be used with the [Open Ephys
> GUI](https://open-ephys.github.io/gui-docs/) via the [ONIX Source
> plugin](https://open-ephys.github.io/gui-docs/User-Manual/Plugins/Onix-Source.html),
> though it covers [a subset of ONIX
> features](https://open-ephys.github.io/gui-docs/User-Manual/Plugins/Onix-Source.html#onix-support)
> compared to `OpenEphys.Onix1`. See the [software
> comparison](https://open-ephys.github.io/onix-docs/Software%20Guide/index.html#software-comparison)
> for details.
