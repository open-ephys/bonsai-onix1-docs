---
uid: breakout_load-data
title: Load Data
---

The following python script can be used to load and plot the data produced by the Breakout Board [example workflow](xref:breakout_workflow).

[!code-python[](../../../scripts/hardware/breakout-board/load-breakoutboard.py)]

> [!NOTE]
> This script memory-maps each Arrow file with [PyArrow](https://arrow.apache.org/docs/python/index.html)
> and only converts the channels it plots to NumPy arrays. For long recordings, see
> [Memory-mapped loading](xref:data-frame-writer#memory-mapped-loading) in the DataFrameWriter tutorial.

[!INCLUDE [data-writing](../../../includes/data-writing.md)]
