# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:assemble_unit` by first forming the core (`form_core`) as a prerequisite, then assembling the unit, ensuring all required outputs are completed before submission.

## Possible Strategies
1. **Form Core First**: Since `assemble_unit` requires `form_core` (as inferred from dependency-w12-r13), execute `form_core` to fulfill this prerequisite.
2. **Direct Assembly**: After confirming `form_core` is available, directly apply `assemble_unit` to produce the target output.
3. **Submission**: Validate the output via inspection and submit using `finish_work_order`.

## Retrieved Lessons
- **direct-tool-application**: Apply tools directly when inputs are available.  
- **dependency-w12-r13**: `assemble_unit` requires `form_core` as a prerequisite.  
- **dependency-w12-r15**: Ensure all listed outputs are completed before invoking `tune_unit` (though not directly relevant here).  

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing has occurred (`starting_stock` indicates no operations).  
2. **Run `form_core`**:  
   - Use the `form_core` tool to produce `output:form_core`.  
   - This step is critical to satisfy the prerequisite for `assemble_unit`.  
3. **Run `assemble_unit`**:  
   - Execute the `assemble_unit` tool after confirming `form_core` is available in `available_outputs`.  
   - This directly produces `output:assemble_unit`.  
4. **Inspect Outputs**:  
   - Use `inspect` to verify `output:form_core` and `output:assemble_unit` are present.  
5. **Submit**:  
   - Use `finish_work_order` to submit the completed workpiece.  

## Cautions
- **Prerequisite Dependency**: `assemble_unit` cannot succeed without `form_core`.  
- **Resource Management**: Ensure sufficient work units (24 available, 1 required for `form_core` and `assemble_unit`).  
- **No Hidden Steps**: This workflow assumes no additional prerequisites (e.g., calibration or joint shaping).  

Current observations and environment feedback always override this skill.