# Resolve Door Positions from Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate precise door positions in model coordinates using plan metrics and wall network data to fulfill the target deliverable.

## Possible Strategies
1. Confirm availability of prerequisite plan data (assembled_plan, metric_mosaic)
2. Execute door position resolution using wall network geometry
3. Validate output meets required coordinate specifications

## Retrieved Lessons
- **resolve-door-positions**: Direct output matches target deliverable
- **dependency-fp12-r07**: Requires wall network data for coordinate resolution
- **dependency-fp12-r12**: Depends on assembled plan metrics

## Execution Checklist
1. **Inspect Inventory**: Verify availability of `assembled_plan` and `metric_mosaic` via `inspect`  
2. **Resolve Door Positions**: Execute `resolve_door_positions` when wall network geometry is validated  
3. **Confirm Output**: Check `door_positions` appears in `available_outputs` after execution  
4. **Publish Deliverable**: Use `publish` once all required artifacts are confirmed in inventory

## Cautions
- Assumes wall network data is derivable from starting stock; may require intermediate processing if missing
- Requires valid plan metrics; fails if critical inputs are incomplete
- Single-use tool; cannot be repeated without voiding the workflow

Current observations and environment feedback always override this skill.