# Cut Openings Workflow for Wall Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the "cut_openings" tool to generate walls_with_openings by sequentially processing wall solids and scheduled openings, ensuring all prerequisites are met.

## Possible Strategies
1. **Generate Wall Solids**: Use `extrude_walls` to create full-height wall solids if not already available in starting_stock.  
2. **Cut Scheduled Openings**: Apply `cut_openings` to incorporate openings into the wall solids.  
3. **Verify Output**: Confirm `walls_with_openings` is in the confirmed inventory before submission.  

## Retrieved Lessons
- **Sequential Processing**: Follow the hierarchy of wall-axis data → wall network → room boundaries → wall footprints → wall solids → openings.  
- **Resource Management**: Track work units and remaining calls to avoid exceeding limits.  
- **Dependency Check**: Ensure `wall_solids` is generated before executing `cut_openings`.  

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to verify available_outputs. If `wall_solids` is missing:  
   - Execute `extrude_walls` to generate it.  
2. **Cut Openings**: Run `cut_openings` to produce `walls_with_openings`.  
3. **Confirm Output**: Ensure `walls_with_openings` is in the confirmed inventory.  
4. **Publish**: Use `publish` only when all required artifacts are validated.  

## Cautions
- **Prerequisite Check**: Never skip `extrude_walls` if `wall_solids` is not in starting_stock.  
- **Single-Use Rule**: Do not repeat `cut_openings` or `extrude_walls` once executed.  
- **Resource Constraints**: Monitor work_units (start with 12) and remaining_calls (start with 14).  
- **Inventory Validation**: Always verify `walls_with_openings` is confirmed before submission.  

Current observations and environment feedback always override this skill.