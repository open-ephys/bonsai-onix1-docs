---
uid: tutorials
title: Tutorials
---

This section contains tutorials that demonstrate how to make the most of
the `OpenEphys.Onix1` Bonsai package by combining ONIX with third party software tools.

Tutorials include:

- [Process & Listen to Ephys Data](xref:ephys-process-listen): serves as a primer for processing
  data in Bonsai.
- [Visualize Data in the Open Ephys GUI](xref:ephys-socket): teaches how to stream ephys data from
  Bonsai to the Open Ephys GUI through an intermediary TCP connection for advanced visualizations.
- [Calibrate TS4231 Measurements](xref:calibrate-ts4231): demonstrates how to convert TS4231
  position coordinates from the TS4231 device reference frame to a reference frame that is more
  intuitive or relevant to the experimental system using the TS4231V1 Position Calibration GUI.
- [Using DataFrameWriter to Save Data](xref:data-frame-writer): explains how to add the
  `DataFrameWriter` operator to an acquisition workflow to save data in the Apache Arrow file
  format which supports efficient random access and partial loading of large datasets. This tutorial
  also includes guidance on compression and how to load the resulting files in Python.
- [Segmenting Data and Manually Starting/Stopping Recording](xref:segment-toggle-recordings):
  explains how to segment data into a series of smaller files. Each stream can be split after a set
  number of samples, or all streams can be split at the same moments on a timer. The tutorial also
  shows how to start and stop recording with a button on the breakout board.
- [Using Long Tethers](xref:long-tethers): explains what limits tether length and how to set the
  port voltage manually to deliver enough power to the headstages over long tethers.
- [Restarting Recordings on Error](xref:restart-on-error): shows how to wrap an acquisition workflow
  so that it automatically closes the hardware, reopens it, and starts a new set of data files when
  an error occurs or when a headstage stops sending data.
