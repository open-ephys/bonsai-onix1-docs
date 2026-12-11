---
uid: rhs2116_load-data
title: Load Data
---

The following python script can be used to load and plot the data produced by the Headstage Rhs2116
[example workflow](xref:rhs2116_workflow).

> [!NOTE]
> This script memory-maps each Arrow file with [PyArrow](https://arrow.apache.org/docs/python/index.html)
> and only converts the samples and channels it plots to NumPy arrays. For long recordings, see
> [Memory-mapped loading](xref:data-frame-writer#memory-mapped-loading) in the DataFrameWriter tutorial.

[!code-python[](../../../scripts/hardware/rhs2116/load-rhs2116.py)]

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
