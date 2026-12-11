---
uid: tutorials
title: Tutorials
---

This section contains tutorials that go beyond the basics of acquiring data with
the `OpenEphys.Onix1` Bonsai package: setting up, configuring, and calibrating
hardware; visualizing, saving, and loading data; processing data in Bonsai; and
streaming data to other software.

Tutorials include:

- [Process & Listen to Ephys Data](xref:ephys-process-listen): serves as a primer for processing
  data in Bonsai.
- [Calibrate TS4231 Measurements](xref:calibrate-ts4231): demonstrates how to convert TS4231
  position coordinates from the TS4231 device reference frame to a reference frame that is more
  intuitive or relevant to the experimental system using the TS4231V1 Position Calibration GUI.
- [Using DataFrameWriter to Save Data](xref:data-frame-writer): explains how to add the
  `DataFrameWriter` operator to an acquisition workflow to save data in the Apache Arrow file
  format which supports efficient random access and partial loading of large datasets. This tutorial
  also includes guidance on compression and how to load the resulting files in Python.
- [Segmenting Recordings](xref:segment-toggle-recordings): explains how to control when new
  recording files are created. Each stream can be split after a set number of samples, or all
  streams can be split at the same moments on a timer. The tutorial also
  shows how to start and stop recording with a button on the breakout board.
- [Using Long Tethers](xref:long-tethers): explains what limits tether length and how to set the
  port voltage manually to deliver enough power to the headstages over long tethers.
- [Restarting Recordings on Error](xref:restart-on-error): shows how to wrap an acquisition workflow
  so that it automatically closes the hardware, reopens it, and starts a new set of data files when
  an error occurs or when a headstage stops sending data.
- [Configuring Neuropixels Probes](xref:neuropixels-configuration): describes the Neuropixels
  configuration GUI in full: giving each probe a channel map, choosing and pinning
  electrodes, setting gain and reference, finding active electrodes with the electrode survey, and
  saving the configuration to the workflow and the ProbeInterface file.
- [Viewing Ephys and Analog Data](xref:view-ephys-data): shows how to set up a WaveformScope for
  headstage ephys data or the breakout board's analog inputs, and use it to inspect the signals
  with trace plots, the heatmap, the timebase, cursors, and clipping warnings.
- [Viewing Neuropixels Data](xref:view-neuropixels-data): shows how to use a ProbeScope to
  visualize Neuropixels data, with the same features as the WaveformScope plus band filtering,
  spike detection, and each electrode's spike rate shown on the probe.
- [Send Data to the Open Ephys GUI](xref:ephys-socket): teaches how to stream ephys data from
  Bonsai to the Open Ephys GUI over a TCP connection, to use the GUI's processing plugins and
  visualizers alongside a Bonsai workflow.
