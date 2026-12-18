# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:activate_joint` by leveraging the pre-existing `treated_core` stock and executing necessary processing steps in sequence.

## Possible Strategies
1. **Confirm Prerequisites**: Verify the `treated_core` is available from starting stock (no action needed, as stated).
2. **Shape the Joint**: Use `shape_joint` to generate `shaped_joint` (required input for `activate_joint`).
3. **Activate the Joint**: Use `activate_joint` to produce the target `output:activate_joint`.
4. **Final Submission**: Use `finish_work_order` to submit the completed output after validation.

## Retrieved Lessons
- **dependency-w03-r02**: Directly use `shape_joint` and `activate_joint` without redundant steps since `treated_core` is already present.
- **dependency-w03-r18**: Ensure all required outputs (`output:activate_joint`) are complete before submission.
- **dependency-w03-r11**: Avoid missing prerequisites (e.g., `treat_core`) but confirm `treated_core` is already available.

## Execution Checklist
1. **Confirm Treated Core Availability**: Starting stock explicitly includes `treated_core` (no action required).  
2. **Run Shape Joint**:  
   - Tool: `shape_joint`  
   - Input: None (no prerequisites listed for this step)  
   - Output: `output:shape_joint`  
3. **Run Activate Joint**:  
   - Tool: `activate_joint`  
   - Input: `output:shape_joint` (assumed prerequisite based on sequential logic)  
   - Output: `output:activate_joint` (target)  
4. **Inspect Outputs**:  
   - Tool: `inspect`  
   - Verify `output:activate_joint` is in `available_outputs` and work units remain sufficient.  
5. **Submit via finish_work_order**:  
   - Tool: `finish_work_order`  
   - Confirm target output is met before submission.  

## Cautions
- **Order Dependency**: `shape_joint` must complete before `activate_joint` (no retry allowed).  
- **Work Units**: Ensure at least 2 work units remain (24 initial, 2 used for processing).  
- **No Redundancy**: Avoid reprocessing `treated_core` or other pre-existing outputs.  
- **Submission Timing**: Only use `finish_work_order` after `inspect` confirms `output:activate_joint` is available.  

Current observations and environment feedback always override this skill.