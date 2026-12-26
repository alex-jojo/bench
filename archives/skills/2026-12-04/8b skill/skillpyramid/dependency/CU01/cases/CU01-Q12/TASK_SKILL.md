# Skill: Preview and Print Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify `preview_ready` and `print_ready` are confirmed in `available_outputs` before submission for a workstation installation task requiring only these two outputs.

## Possible Strategies
- Directly submit after verifying `preview_ready` and `print_ready` via `inspect` since they are listed in `starting_stock`.

## Retrieved Lessons
- Use `inspect` to confirm outputs are available (from `dependency-cu01-cu01-r12` and `runtime-installation`).
- Avoid unnecessary installations to prevent voiding the image (from `dependency-cu01-cu01-r02`).

## Execution Checklist
1. **Inspect Available Outputs**:  
   - Execute `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
   - Verify no missing prerequisites (though none are required for this task).  

2. **Submit Installation**:  
   - Execute `submit_installation` when both required outputs are confirmed.  

## Cautions
- Starting_stock claims `preview_ready` and `print_ready` are present, but explicit confirmation via `inspect` is required.  
- Installing existing components (e.g., `preview_ready`, `print_ready`) would void the image.  
- Ensure no other prerequisites are missing, though the task only requires these two outputs.  

Current observations and environment feedback always override this skill.