This page describes the launch controls on a Campaign Stage page, including test launches and how the Last Split reset affects them.

## Launch Campaign Stage Jobs Now

This runs a normal launch for the stage using the current Login/Setup, Job Type, Dataset/Split Type, and Parameter Overrides.
You will be asked to confirm the launch, and then you are redirected to the launch output page.
If the stage uses a split type that iterates through slices, the "Last Split" value is advanced after each launch.
For a broader walkthrough of campaign staging and launching, see the [User Documentation](https://github.com/fermitools/poms/wiki/user-documentation).

## Launch Campaign Stage Test Jobs Now

This runs the same launch command but marks the submission as a test and applies the stage's Test Parameter Overrides.
If a Test Split Type is configured for the stage, that split type is used; otherwise it uses the standard split type and dataset.
Test launches still advance "Last Split", so they can affect which slice is used by the next production launch.
If you set test fields in the GUI editor, see the [GUI Workflow Editor User Guide](https://github.com/fermitools/poms/wiki/gui-workflow-editor-user-guide).

## Last Split, Reset, and the Edit Icon

"Last Split" tracks the most recent split position for the stage.
Clicking the Reset button clears "Last Split" so the next launch starts over at the first slice for the current split type.
The edit icon opens the Last Split Editor, where you can set the last split to a specific snapshot or custom value.
Reset and edits apply to both Launch and Launch Test, because they share the same "Last Split" value.
Reset does not delete existing submissions; it only changes the split pointer for future launches.
Use Reset with care if you want to re-run earlier slices, or if you see "No more splits in this campaign."
