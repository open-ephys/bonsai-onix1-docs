---
uid: restart-on-error
title: Restarting Recordings on Error
---

Long recording sessions can be interrupted by errors. For example, a headstage
tether might be briefly disconnected, the
[hardware buffer](xref:tune-readsize#optional-technical-background-the-hardware-buffer-and-readsize)
might overflow, or a data file might fail to be written. The example workflows
presented in the [User Guide](xref:getting-started) will stop if one of these
errors occurs, requiring manual intervention to restart the workflow. Instead,
this tutorial shows how to automatically restart acquisition and start producing
a fresh set of data files whenever an error occurs.

Before starting this tutorial, follow these steps from the [Getting
Started](xref:getting-started) guide:

- [Install or update the required Bonsai packages](xref:install-configure-bonsai#installing-packages).
- Review the [data acquisition quick start guide](xref:data-acq-quick-start)
  for your hardware.

Copy the following workflow into the Bonsai workflow editor by hovering over the
workflow image and clicking on the clipboard icon that appears. Open Bonsai and
paste this workflow by clicking the Bonsai workflow editor pane and pressing
<kbd>Ctrl+V</kbd>.

::: workflow
![SVG of workflow that restarts acquisition on error](../../workflows/tutorials/restart-on-error/restart-on-error.bonsai)
:::

The top-level workflow contains only three nodes:

1. `AcquisitionWorkflow` is a <xref:Bonsai.Reactive.CreateObservable> node.
   This is where you put the workflow you would normally use to acquire and
   save data, including hardware configuration, acquisition, and data writing.
   Nothing inside it runs until something subscribes to its output. Double-click the
   `AcquisitionWorkflow` node to inspect the workflow inside it. In this case,
   `AcquisitionWorkflow` contains a workflow that acquires and saves data from a
   NeuropixelsV2e Headstage. To learn more about using this headstage, see the
   [NeuropixelsV2e Headstage user guide](xref:np2e).

   ::: workflow
   ![SVG of acquisition workflow inside AcquisitionWorkflow](../../workflows/tutorials/restart-on-error/acquisition.bonsai)
   :::

   This same approach works for any hardware/workflow. Simply replace the
   workflow inside `AcquisitionWorkflow` with the one you want to run.
2. <xref:Bonsai.Reactive.Switch> subscribes to the observable that
   `AcquisitionWorkflow` emits, which starts the acquisition workflow inside it.
3. <xref:Bonsai.Reactive.Retry> passes data through unchanged until an error
   occurs. When an error reaches `Retry`, it unsubscribes from the upstream
   sequence and then subscribes to it again.

Any error raised by a node inside `AcquisitionWorkflow` triggers a restart.
When an error occurs, the connection to the hardware is closed and every file
writer closes its file. `Retry` then starts the acquisition workflow again from
the beginning: the hardware is reopened and reconfigured, acquisition restarts,
and new files are opened.

> [!TIP]
> - `Retry` restarts the acquisition workflow with no limit. If the cause of the
>   error does not go away, for example because a headstage is unplugged or the
>   disk is full, the workflow restarts in a continuous loop. Bonsai does not
>   display the errors, no data is recorded, and each attempt can create a new
>   set of empty files. If you would like to avoid this, replace `Retry` with
>   <xref:Bonsai.Reactive.RetryCount>. Its `Count` property is the maximum
>   number of times the acquisition workflow runs, counting the first run. For
>   example, with `Count` set to 3, the workflow runs once and is retried up to
>   two times. If every run fails, the workflow stops and Bonsai displays the
>   error.
> - Every restart can open a new set of files. To avoid overwriting files, set the
>   `Overwrite` property of every file writer to `False` and its `Suffix`
>   property to `FileCount` or `Timestamp`, as in this example. Each restart then
>   saves to new files with an incremented number or a timestamp in their names.
