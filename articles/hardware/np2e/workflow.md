---
uid: np2e_workflow
title: NeuropixelsV2e Headstage Example Workflow
---

The example workflow below can be copy/pasted into the Bonsai editor using the
clipboard icon in the top right. This workflow:

- Captures electrophysiology data from the Neuropixels 2.0 probe(s), saves it
  to disk, and displays it live alongside a schematic of each probe.
- Captures orientation data from the Bno055 IMU and saves it to disk.
- Monitors the NeuropixelsV2e Headstage port status.
- Automatically commutates the tether if there is a proper commutator
  connection.

::: workflow
![/workflows/hardware/np2e/np2e.bonsai workflow](../../../workflows/hardware/np2e/np2e.bonsai)
:::

[!INCLUDE [data-writing](../../../includes/data-writing.md)]

> [!TIP]
> It is possible to test the headstage connection without any probes connected
> by disabling the
> [Neuropixelsv2eData nodes](xref:OpenEphys.Onix1.NeuropixelsV2eData) and only
> streaming from [Bno055Data nodes](xref:OpenEphys.Onix1.PolledBno055Data).

> [!NOTE]
> The NeuropixelsV2eBeta Headstage example workflow
> (<a href="~/workflows/hardware/np2ebeta/np2ebeta.bonsai" download>download
> here</a>) is nearly identical to the NeuropixelsV2e Headstage example
> workflow. Follow the pages in the NeuropixelsV2e Headstage Guide to learn how
> it works.
