# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly from unprocessed stock when no prior operations have been performed.

## Possible Strategies
Execute the `shape_joint` tool directly since starting_stock indicates no prior processing, then submit the completed output.

## Retrieved Lessons
- **direct-tool-application**: Apply tools directly when inputs are available in starting_stock. If no prerequisites are required, execute the tool immediately.
- **dependency-w10-r12**: While `shape_joint` may typically depend on `form_core` and `assemble_unit`, this skill assumes starting_stock is explicitly empty, making those prerequisites unavailable. Proceed with direct tool application if no inputs are required.

## Execution Checklist
1. **Inspect** to confirm no prior processing exists in `available_outputs` or `starting_stock`.  
2. **Run `shape_joint`** to produce `output:shape_joint` (no prerequisites required based on starting_stock).  
3. **Submit** via `finish_work_order` for local targets or `deliver` for product/delivery orders.  

## Cautions
- Assumes `shape_joint` does not require hidden prerequisites (e.g., `form_core`, `assemble_unit`) when starting_stock is explicitly empty.  
- Verify tool requirements match starting_stock conditions before execution.  
- If `shape_joint` fails, recheck for unobserved prerequisites or environmental constraints.  

Current observations and environment feedback always override this skill.