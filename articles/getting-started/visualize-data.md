---
uid: visualize-data
title: Data Visualization
---

Bonsai displays data using [type
visualizers](https://bonsai-rx.org/docs/articles/editor.html?#type-visualizers),
windows that plot or inspect the output of an operator in real time.
Double-click any node while the workflow is running to open its visualizer.

## Select data member(s)

Some data types, such as the [data frames](xref:data-elements) produced by
[data source operators](xref:datasource), are composed of multiple grouped data
elements, and often have no type visualizer that shows their data in a
meaningful way. To visualize one of these elements, first [select that
member](xref:workflow-editor#selecting-members-of-an-operators-output) of the
operator's output with a `MemberSelector` operator.

## Select visualizers

Select the visualizer you would like to use for visualizing data:

1. Right-click the node producing the data you would like to visualize.
1. Hover the cursor over the "Select Visualizer" option in the context menu.
1. Click the visualizer you would like to use from the list of visualizers.

^^^
<video controls>
    <source src="../../images/set-visualizer.mp4" type="video/mp4">
</video>
^^^ Choosing a visualizer for an operator from the "Select Visualizer" option of its context menu. A blue circle marks a right click and a yellow circle marks a left click.

At this point, the visualizer should open when the workflow is started.

> [!NOTE]
> If you don't see data in the visualizer, check that:
>
> - The device from which you are trying to read is enabled.
> - The conditions required for the operator to produce data are met. Some
>   operators only produce data in response to external events, rather than at a
>   fixed rate. For example, the <xref:OpenEphys.Onix1.DigitalInput> operator,
>   when no sample rate is configured, only produces data when the digital port
>   status changes state. Similarly, the
>   <xref:OpenEphys.Onix1.TS4231V1PositionData> operator only produces data when
>   the TS4231 receivers are within range of the lighthouse transmitters.

> [!TIP]
> Visualizers can be selected while the workflow is running which is helpful for
> more quickly trying different visualizer options in succession if you are
> unsure about which one you want to use.

## Configure visualizers

Some visualizers, in particular those that involve plots, allow additional
configuration. Use the toolbar along the bottom of the visualizer window to gain
access to configuration options.

For example, the MatVisualizer allows configuration of:

- X and Y scale: click to toggle between "auto" and fixed values.
- Channel view: click the grid square to toggle between superimposed or separate
- History Length: click the arrow and configure the number of samples displayed
  in the plot.
- Display Previous: click the arrow and configure the amount of buffers
  displayed in the plot.
- Channel Offset: click the arrow and configure the Y offset.
- Channels per Page: click the arrow and configure the amount of channels
  displayed per visualizer page. The page number is displayed at the top of the
  visualizer. Move between pages by using the PageUp and PageDn keys on the
  keyboard.

^^^
<video controls>
  <source src="../../images/visualize-data.mp4" type="video/mp4">
</video>
^^^ Starting the workflow to open a MatVisualizer, then configuring it from the toolbar along the bottom of its window. A blue circle marks a right click and a yellow circle marks a left click.

> [!TIP]
> For other data visualization options, additional visualizers are available as
> standalone operators and can be found in the `Bonsai.Design.Visualizers`
> package. These visualizer operators must be connected to an operator that
> produces a sequence of compatible data. The visualizer window can be opened by
> double-clicking the visualizer node instead of the preceding data node.

## Use dedicated visualizer nodes

Bonsai's default type visualizers work with any type of data, so they can't offer
features specific to one kind of data, such as ephys or Neuropixels data. For
this reason, Bonsai supports nodes that serve as dedicated visualizers for
specific data. `OpenEphys.Onix1.Design` comes with the
following dedicated visualizer nodes:

- [WaveformScope](https://open-ephys.github.io/bonsai-ephysvisualization/articles/waveform-scope.html),
  a generic node for viewing analog and ephys data.
  ^^^
  ![A WaveformScope showing 64 channels of ephys data](../../images/tutorials/view-ephys-data/waveform-scope-plain.png)
  ^^^ A `WaveformScope` showing 64 channels of ephys data as traces. It shows data from any device.
- [NeuropixelsV1ProbeScope and NeuropixelsV2ProbeScope](xref:view-neuropixels-data),
  which are specific to Neuropixels probes and place a schematic of the probe
  beside its waveforms.
  ^^^
  ![A NeuropixelsV2ProbeScope showing every channel as a heatmap, with the probe colored by spike rate](../../images/tutorials/view-neuropixels-data/hero.png)
  ^^^ A `NeuropixelsV2ProbeScope` showing a Neuropixels probe's data as a heatmap. Unlike a `WaveformScope`, it shows where on the probe each channel records.

To use a dedicated visualizer, add its node after the node producing the data,
and set its properties. 

^^^
<video controls>
  <source src="../../images/dedicated-visualizer.mp4" type="video/mp4">
</video>
^^^ Starting from where the previous video left off: adding a `WaveformScope` after a `MemberSelector` that selects `AnalogData`, setting its `SampleRate`, starting the workflow, and double-clicking the node to open its visualizer. A yellow circle marks a left click.

To set up a `WaveformScope` for ONIX hardware, such as a headstage or the
breakout board's analog inputs, see the
[Viewing Ephys and Analog Data](xref:view-ephys-data) tutorial.

Now that you can visualize data, the next step is to [save it](xref:save-data).
