---
uid: np1e_load-data
title: Load Data
---

The following python script can be used to load and plot the data produced by the NeuropixelsV1e
Headstage [example workflow](xref:np1e_workflow).

DataFrameWriter saves channels in channel number order (i.e., from 0 to 383).

> [!NOTE]
> This script memory-maps each Arrow file with [PyArrow](https://arrow.apache.org/docs/python/index.html)
> and only converts the samples and channels it plots to NumPy arrays. For long recordings, see
> [Memory-mapped loading](xref:data-frame-writer#memory-mapped-loading) in the DataFrameWriter tutorial.

[!code-python[](../../../scripts/hardware/np1e/load-np1e.py)]

> [!NOTE]
> - To plot probeinterface data, [save the probe's ProbeInterface file](xref:neuropixels-configuration#saving) 
>   in the same directory as your data.

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
