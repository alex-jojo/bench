# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the pre-assembled plan and required tools, ensuring alignment with structural and spatial constraints.

## Possible Strategies
1. **Confirm Preparatory Data**: Verify that `assembled_plan` and `source_sheets` are available (already confirmed from starting stock).  
2. **Execute Floor Slab Construction**: Run `build_floor_slabs` to generate `floor_slabs` based on room boundaries.  
3. **Validate Output**: Ensure `floor_slabs` is confirmed in the inventory before final submission.  

## Retrieved Lessons
- **complete-model-construction**: Use sequential processing to integrate floor slabs with room boundaries and wall structures.  
- **dependency-fp06-r16**: Align floor slab generation with room tracing and wall modifications to ensure spatial accuracy.  

## Execution Checklist
1. **Inspect Inventory**: Confirm `assembled_plan` is available (already present in starting stock).  
2. **Run `build_floor_slabs`**:  
   - Input: `assembled_plan` (from starting stock).  
   - Output: `floor_slabs` (required deliverable).  
3. **Verify `floor_slabs`**: Ensure it appears in `available_outputs` after execution.  
4. **Publish**: Use `publish` only when `floor_slabs` is confirmed in the inventory.  

## Cautions
- **Single-Use Processing**: Do not repeat `build_floor_slabs` (already completed in this workflow).  
- **Resource Constraints**: Ensure work units are sufficient for `build_floor_slabs` (12 available).  
- **Precondition Check**: If `assembled_plan` is incomplete, the skill will fail (already validated).  

Current observations and environment feedback always override this skill.