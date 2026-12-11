---
uid: np1e_workflow
title: NeuropixelsV1e Headstage Example Workflow
---

The example workflow below can be copy/pasted into the Bonsai editor using the
clipboard icon in the top right. This workflow:

- Captures electrophysiology data from the Neuropixels 1.0 probe, saves it to
  disk, and displays it live alongside a schematic of the probe.
- Captures orientation data from the Bno055 IMU and saves it to disk.
- Monitors the NeuropixelsV1e Headstage port status.
- Automatically commutates the tether if there is a proper commutator
  connection.

::: workflow
![/workflows/hardware/np1e/np1e.bonsai workflow](../../../workflows/hardware/np1e/np1e.bonsai)
:::

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
