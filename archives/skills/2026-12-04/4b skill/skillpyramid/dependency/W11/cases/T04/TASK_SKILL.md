# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:shape_joint` by directly executing the joint-shaping process when no prior operations have been performed on the supplied stock.

## Possible Strategies
1. **Direct Execution**: Since no processing operations have been performed on the supplied stock, the `shape_joint` tool can be executed directly to produce the required output.
2. **Validation**: Confirm that the `shape_joint` tool is applicable and that no prerequisites are missing, as the starting stock indicates no prior processing.

## Retrieved Lessons
- **dependency-w11-r04**: Confirms that the `shape_joint` tool can be directly initiated when the starting stock meets the immediate prerequisite (no prior operations).
- **dependency-w11-r11**: Highlights the workflow for shaped joint production, emphasizing the direct relationship between the starting stock and the required output.

## Execution Checklist
1. **Run the Joint-Shaping Process**:
   - Execute the `shape_joint` tool to generate the `output:shape_joint`.
   - This step is valid because the starting stock indicates no prior operations have been performed.
2. **Submit the Finished Work Order**:
   - Use the `finish_work_order` tool to submit the product for acceptance once the `output:shape_joint` is produced.
   - Ensure that the submission is valid by confirming the presence of the required output in `available_outputs`.

## Cautions
- **No Prior Operations**: Verify that the starting stock is empty and no prior processing steps have been performed, as the `shape_joint` tool requires this condition.
- **Direct Execution**: Avoid unnecessary steps (e.g., calibration or core treatment) since they are not required for this target.
- **Single-Use Processing**: Ensure that the `shape_joint` tool is executed only once, as repeating it would scrap the workpiece.

Current observations and environment feedback always override this skill.