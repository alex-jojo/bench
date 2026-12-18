# Produce Shaped Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly when starting_stock indicates no prior processing has been performed, leveraging the `direct-tool-execution` strategy.

## Possible Strategies
1. Execute `shape_joint` directly since no prerequisites are required based on starting_stock status.
2. Verify output availability via `inspect` after execution.
3. Submit the completed output using `finish_work_order`.

## Retrieved Lessons
- **dependency-w06-r12**: Shaped joint can be produced via direct execution if `form_core` and `treat_core` are present, but starting_stock indicates no prior operations. This suggests `shape_joint` may not require prerequisites in this case.
- **direct-tool-execution**: Valid when prerequisites are explicitly met in starting_stock. Here, no prerequisites are assumed for `shape_joint`.
- **dependency-w06-r03**: Joint processing patterns show direct execution is valid for `shape_joint` when no prior steps are required.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing has been performed (`starting_stock` is empty).  
2. **Execute Tool**: Run `shape_joint` to produce `output:shape_joint`.  
3. **Inspect Output**: Use `inspect` to confirm `output:shape_joint` is available and work units remain sufficient (≥1).  
4. **Submit Workpiece**: Use `finish_work_order` to submit the completed output.  

## Cautions
- Assumes `shape_joint` does not require prerequisites (e.g., `form_core`, `treat_core`) due to empty starting_stock.  
- Requires at least 1 work unit remaining after `shape_joint` execution (24 → 23).  
- If `inspect` reveals missing prerequisites, re-evaluate dependencies (e.g., `form_core`, `treat_core`) before retrying.  

Current observations and environment feedback always override this skill.