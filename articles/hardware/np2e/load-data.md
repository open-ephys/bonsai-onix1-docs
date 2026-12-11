---
uid: np2e_load-data
title: Load Data
---

The following python script can be used to load and plot the data produced by the NeuropixelsV2e
Headstage [example workflow](xref:np2e_workflow).

DataFrameWriter saves channels in channel number order (i.e., from 0 to 383).

> [!NOTE]
> This script memory-maps each Arrow file with [PyArrow](https://arrow.apache.org/docs/python/index.html)
> and only converts the samples and channels it plots to NumPy arrays. For long recordings, see
> [Memory-mapped loading](xref:data-frame-writer#memory-mapped-loading) in the DataFrameWriter tutorial.

[!code-python[](../../../scripts/hardware/np2e/load-np2e.py)]

> [!NOTE]
> - To plot probeinterface data, [save the probe's ProbeInterface file](xref:neuropixels-configuration#saving) 
>   in the same directory as your data.
> - By default, this script only populates plots for the Neuropixels 2.0 probe A and leaves plots
>   for Neuropixels 2.0 probe B empty. If you are recording from both probes and want to plot probe
>   B ephys and probe data, uncomment the relevant lines in the script.

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
