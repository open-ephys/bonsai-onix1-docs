---
uid: restart-on-error
title: Restarting Recordings on Error
---

When a node in a Bonsai workflow reports an error, Bonsai stops the whole
workflow and displays the error, so that problems are seen as soon as they
happen. In a long, unattended recording, this also means that a short-lived
problem ends the recording until someone restarts it. For example, a worn
tether might corrupt a frame of data so that it fails its CRC check, or a node
from another package, such as the National Instruments nodes in Bonsai.DAQmx,
might report a transient error from its hardware. This tutorial shows how to
make an acquisition workflow, such as the examples in the
[User Guide](xref:getting-started), restart on its own after an error and save
to a new set of data files each time. It then shows how to also restart the
acquisition workflow when a headstage stops sending data without reporting an
error.

Before starting this tutorial, follow these steps from the [Getting
Started](xref:getting-started) guide:

- [Install or update the required Bonsai packages](xref:install-configure-bonsai#installing-packages).
- Review the [data acquisition quick start guide](xref:data-acq-quick-start)
  for your hardware.

## Restarting after an error

Copy the following workflow into the Bonsai workflow editor by hovering over the
workflow image and clicking on the clipboard icon that appears. Open Bonsai and
paste this workflow by clicking the Bonsai workflow editor pane and pressing
<kbd>Ctrl+V</kbd>.

::: workflow
![SVG of workflow that restarts acquisition on error](../../workflows/tutorials/restart-on-error/restart-on-error.bonsai)
:::

The top-level workflow runs the acquisition workflow, records each error that
ends a run, and starts the acquisition workflow again. It contains these nodes:

1. `AcquisitionWorkflow` is a <xref:Bonsai.Reactive.CreateObservable> node,
   which contains a nested workflow. The acquisition workflow that you would
   otherwise run on its own, including hardware configuration, acquisition, and
   data writing, goes inside it. Double-click the `AcquisitionWorkflow` node to
   open the nested workflow. In this example, it acquires and saves data from a
   NeuropixelsV2e Headstage. To learn more about using this headstage, see the
   [NeuropixelsV2e Headstage user guide](xref:np2e).

   ::: workflow
   ![SVG of acquisition workflow inside AcquisitionWorkflow](../../workflows/tutorials/restart-on-error/acquisition.bonsai)
   :::

   Most nodes output a sequence of data values. A `CreateObservable` node's
   output sequence instead contains a single value: its nested workflow, not
   yet started. The nested workflow starts only when another node subscribes to
   `CreateObservable`, that is, asks to receive its data.
   Each subscription starts a new, independent run of the nested workflow, with
   its own connection to the hardware and its own data files. The acquisition
   workflow is therefore no longer the whole recording: each run of it is one
   session in a series.

   The same approach works with any hardware: replace the nested workflow with
   the one you want to run.
2. <xref:Bonsai.Reactive.DelaySubscription> waits for the time set by its
   `DueTime` property, one second in this example, before it subscribes to the
   sequence that `AcquisitionWorkflow` outputs. Each run therefore starts one
   second after it is requested.

   A run can fail while it is starting, for example because a configured
   headstage is not connected. The hardware is configured during the
   subscription that starts the run, so the error reaches `Retry` before that
   subscription has finished. Without `DelaySubscription`, `Retry` would
   subscribe again straight away, inside the subscription that has not
   finished, and the next run would fail in the same way. The runs would follow
   each other in an endless loop: the subscription that Bonsai made when you
   started the workflow never finishes, so Bonsai has no way to cancel it, and
   the workflow keeps running after you press **Stop**. You would have to close
   Bonsai.

   With `DelaySubscription`, `Retry` only asks for a new run, which then starts
   from a timer one second later. The subscription that Bonsai made finishes,
   so **Stop** works between runs. If you press **Stop** while a run is
   starting, the workflow stops once that run has started or failed. The pause
   also gives the hardware time to settle before it is configured again.
3. <xref:Bonsai.Reactive.Switch> subscribes to the sequence that
   `DelaySubscription` passes on, which starts a run of the acquisition
   workflow, and passes on the data that the run produces.
4. <xref:Bonsai.Reactive.Materialize>, `LogErrors`, and
   <xref:Bonsai.Reactive.Dematerialize> record each error before it reaches
   `Retry`. They are needed because `Retry` handles every error itself, so
   Bonsai never sees or displays it.
   - `Materialize` turns each notification that it receives, including an
     error, into an ordinary value, which other nodes can inspect like data.
     The `Exception` property of a value is set only if the value stands for an
     error.
   - `LogErrors` is a <xref:Bonsai.Reactive.Sink> node: it passes the values it
     receives on unchanged, and also sends them into its nested workflow.
     Double-click it to open the nested workflow. There, an
     `ExpressionCondition` node keeps only the values whose `Exception` property
     is set, an `ExpressionTransform` node takes the error message and replaces
     its tabs and line breaks with spaces, and a `CsvWriter` adds a row with the
     time and the message to `restart-errors.csv`. The `Delimiter` property of
     the `CsvWriter` is set to `\t`, so the time and the message are separated
     by a tab. A comma would not work as the delimiter, because error messages
     often contain commas. To see errors as they happen, open the visualizer of
     the nested `ExpressionTransform` node.
   - `Dematerialize` turns the values back into notifications, so that an error
     reaches `Retry` as an error again.
5. <xref:Bonsai.Reactive.Retry> passes on the data it receives unchanged. When
   it receives an error instead, it does not pass the error on. Instead, it
   subscribes again to the node before it, which in turn subscribes again to
   the nodes before it.

Putting this together, when a node in the acquisition workflow reports an
error, the run it belongs to ends: every node in the run stops, the connection
to the hardware is closed, and every file writer closes its file. The error is
then passed on to `Switch`, recorded by `LogErrors`, and passed on to `Retry`.
Without `Retry`, the error would reach the end of the top-level workflow and
stop it. Instead, `Retry` subscribes again. The new subscription passes back
through the upstream nodes, resubscribing to `AcquisitionWorkflow` about a
second later. A new run then starts from the beginning: the hardware is
reopened and reconfigured, acquisition starts, and new files are opened.

> [!TIP]
> - `Retry` subscribes again after every error, with no limit. If an error
>   occurs in every run, for example because a headstage is not connected or the
>   disk is full, the acquisition workflow restarts in a continuous loop. Bonsai
>   does not display the errors, no data is recorded, and each run can create a
>   new set of empty files. `LogErrors` adds a row to `restart-errors.csv` for
>   each failed run, so check it if a recording is missing data. To limit the
>   number of runs, replace `Retry` with <xref:Bonsai.Reactive.RetryCount>. Its
>   `Count` property is the maximum number of runs, counting the first one. For
>   example, with `Count` set to 3, the acquisition workflow runs once and is
>   restarted up to two times. If the third run also ends with an error,
>   `RetryCount` passes the error on, the workflow stops, and Bonsai displays
>   the error.
> - Each run opens new data files. So that a run does not overwrite the files
>   of earlier runs, set the `Overwrite` property of every file writer to
>   `False` and its `Suffix` property to `FileCount` or `Timestamp`, as in this
>   example. Each run then saves to files with an incremented number or a
>   timestamp in their names.

## Restarting when data stops

The workflow above restarts the acquisition workflow only when a node reports an
error. There might be times when you want to restart a workflow due to other
conditions. For example, if a headstage loses power because its tether is
momentarily disconnected during acquisition, it might stop sending data while
every node keeps running. The recording then continues without data from that
headstage until someone notices. To restart the acquisition workflow in this
case, turn a pause in the data stream into an error.

Copy the following workflow into Bonsai in the same way as the previous one:

::: workflow
![SVG of workflow that restarts acquisition on error or when data stops](../../workflows/tutorials/restart-on-error/restart-on-timeout.bonsai)
:::

The top-level workflow is the same as in the previous section. Only the
acquisition workflow inside `AcquisitionWorkflow` has changed:

::: workflow
![SVG of acquisition workflow with TimeoutAfterFirstFrame inside AcquisitionWorkflow](../../workflows/tutorials/restart-on-error/acquisition-timeout.bonsai)
:::

The data of each probe now ends in a `TimeoutAfterFirstFrame` group node. If no
frame arrives for one second, the `Timeout` node in its nested workflow reports
an error. The run then ends and is restarted like after any other error, and
`LogErrors` adds a row for the timeout error to `restart-errors.csv`.
Double-click `TimeoutAfterFirstFrame` to open its nested
workflow:

::: workflow
![SVG of workflow inside TimeoutAfterFirstFrame](../../workflows/tutorials/restart-on-error/timeout-after-first-frame.bonsai)
:::

<xref:Bonsai.Reactive.Timeout> passes on the frames it receives and reports an
error if no frame arrives for the time set by its `DueTime` property, one second
in this example. <xref:Bonsai.Reactive.Take> passes on the first frame and then
completes. <xref:Bonsai.Reactive.Concat> passes on the frames from `Take`, and
then, once `Take` has completed, subscribes to `Timeout` and passes on its
frames. `Timeout` therefore starts timing only after the first frame has
arrived, so that the time taken to configure the hardware at the start of each
run does not cause an error.

To check other data in the same way, add a `TimeoutAfterFirstFrame` after any
node that produces data at a regular rate. Set `DueTime` longer than the longest
expected interval between frames, so that the timeout does not end runs that are
working normally.
