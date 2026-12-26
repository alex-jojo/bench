# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by fulfilling all prerequisites, including shaping the joint and verifying core treatment, then submit the completed product.

## Possible Strategies
1. Confirm `output:treat_core` is available from starting_stock.
2. Produce `output:shape_joint` if not already present.
3. Execute `assemble_unit` processing.
4. Verify outputs via inspection.
5. Submit using `finish_work_order`.

## Retrieved Lessons
- **dependency-w08-r13**: Requires `output:treat_core` and `output:shape_joint` for `assemble_unit`.  
- **treat-core-production**: Directly uses `treat_core` from starting_stock.  
- **dependency-w08-r05**: Sequences joint shaping and assembly.  

## Execution Checklist
1. **Check Prerequisites**:  
   - Confirm `output:treat_core` is present (starting_stock).  
   - Verify `output:shape_joint` is available (if not, run `shape_joint`).  
2. **Execute Assembly**:  
   - Run `assemble_unit` to produce `output:assemble_unit`.  
3. **Inspect Outputs**:  
   - Use `inspect` to confirm `output:assemble_unit` is in `available_outputs`.  
4. **Submit**:  
   - Use `finish_work_order` to complete the work order.  

## Cautions
- **Missing Shape Joint**: If `output:shape_joint` is absent, producing it is critical to avoid prerequisite failures.  
- **Single-Use Compliance**: Repeating `shape_joint` or `assemble_unit` scraps the workpiece.  
- **Resource Limits**: Ensure sufficient work_units (24 available) for all steps.  
- **Submission Tool**: Use `finish_work_order`, not `deliver`, for local product targets.  

Current observations and environment feedback always override this skill.