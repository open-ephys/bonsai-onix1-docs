---
uid: ucla-miniscope-v4_workflow
title: UCLA Miniscope v4 Example Workflow
---

The example workflow below can be copy/pasted into the Bonsai editor using the
clipboard icon in the top right. This workflow:

- Captures image data from the UCLA Miniscope v4 Camera System and saves it to
  disk.
- Captures orientation data from the Bno055 IMU and saves it to disk.
- Monitors the UCLA Miniscope v4 port status.
- Automatically commutates the tether if there is a proper commutator
  connection.

::: workflow
![/workflows/hardware/ucla-miniscope-v4/ucla-miniscope-v4.bonsai workflow](../../../workflows/hardware/ucla-miniscope-v4/ucla-miniscope-v4.bonsai)
:::

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
