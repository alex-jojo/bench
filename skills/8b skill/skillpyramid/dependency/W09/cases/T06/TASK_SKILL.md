# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:form_core` directly when no prerequisites are required, ensuring minimal calls and resource efficiency.

## Possible Strategies
1. **Confirm Prerequisites**: Use `inspect` to verify no prior operations are required (starting_stock indicates no processing has been performed).
2. **Direct Execution**: Execute `form_core` directly as it is the target output and no prerequisites are listed in starting_stock.
3. **Submission**: Submit the completed workpiece via `finish_work_order` for local acceptance.

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when prerequisites are confirmed via inspection (applies here as no prerequisites are listed).
- **dependency-w09-r11**: While `form_core` typically requires `treat_core`, this task's starting_stock explicitly states no prior operations, so `treat_core` is not assumed.

## Execution Checklist
1. **Inspect** the workpiece to confirm no prerequisites are missing (starting_stock indicates no prior operations).  
2. **Execute `form_core`** to produce the target output.  
3. **Verify** `output:form_core` appears in `available_outputs` via `inspect`.  
4. **Submit** using `finish_work_order` for local acceptance.  

## Cautions
- **Prerequisite Assumption**: This approach assumes no hidden prerequisites (e.g., `treat_core`). If prerequisites are required but not listed in starting_stock, this skill will fail.  
- **Resource Check**: Ensure sufficient work units (24 available; `form_core` costs 1 work unit).  
- **Submission Tool**: Use `finish_work_order` as specified in the work order, not `deliver`.  

Current observations and environment feedback always override this skill.