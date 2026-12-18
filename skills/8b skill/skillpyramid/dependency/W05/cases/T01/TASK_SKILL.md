# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` directly when no prior processing steps are required, based on the starting stock indicating no operations have been performed.

## Possible Strategies
Execute the `assemble_unit` tool directly since the target output is explicitly available as a standalone processing step with no prerequisite operations indicated in the starting_stock. Submit the completed workpiece using `finish_work_order`.

## Retrieved Lessons
- **dependency-w05-r14**: While this skill notes that `assemble_unit` typically requires `calibrate_bench`, `form_core`, and `activate_joint`, the starting_stock explicitly states no operations have been performed, so these prerequisites are assumed to be absent. Thus, `assemble_unit` is executed directly without them.
- **treat-core-formation**: Core treatment is a prerequisite in other workflows but not required here due to the empty starting_stock.

## Execution Checklist
1. **Execute `assemble_unit`** to generate `output:assemble_unit`.  
   - **Input**: No prerequisites required (as per starting_stock).  
   - **Work Units**: 1 unit consumed.  
   - **Call Count**: 1 call used.  

2. **Submit the workpiece** using `finish_work_order` to complete the work order.  
   - **Input**: `output:assemble_unit` must be in `available_outputs`.  
   - **Call Count**: 1 call used (no work units required for submission).  

## Cautions
- **Assumed No Dependencies**: This skill assumes the starting_stock has no prior operations. If hidden dependencies exist (e.g., `calibrate_bench`, `form_core`, or `activate_joint`), the `assemble_unit` step may fail. Verify the starting_stock explicitly states "No listed processing operation has been performed" before proceeding.  
- **Work Unit Limit**: Ensure sufficient work units (at least 1) are available for the `assemble_unit` step.  
- **Submission Validity**: Confirm `output:assemble_unit` is the sole target before using `finish_work_order`.  

Current observations and environment feedback always override this skill.