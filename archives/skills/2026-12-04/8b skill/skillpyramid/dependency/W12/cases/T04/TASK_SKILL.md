# Direct Shaped Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:shape_joint` directly from starting stock without intermediate processing steps when no prerequisites are required.

## Possible Strategies
1. Verify starting stock has no prior operations
2. Execute `shape_joint` tool directly to generate output
3. Confirm output availability via inspection
4. Submit using `finish_work_order` for local acceptance

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when no hidden prerequisites exist
- **dependency-w12-r12**: Verify prerequisites via inspection before execution (even if none are required)
- **dependency-w12-r04**: Shape_joint can be executed directly if activate_joint is present, but starting_stock is empty here

## Execution Checklist
- Confirm starting_stock shows "No listed processing operation has been performed"
- Execute `shape_joint` tool (no inputs required)
- Inspect to verify `output:shape_joint` appears in available_outputs
- Submit using `finish_work_order` for local target acceptance

## Cautions
- Assumes no hidden prerequisites (explicitly confirmed by starting_stock state)
- Requires inspection before and after execution to verify state
- Cannot be used if any prerequisites (like calibration) are implicitly required
- Starting_stock must be explicitly confirmed as empty before execution

Current observations and environment feedback always override this skill.