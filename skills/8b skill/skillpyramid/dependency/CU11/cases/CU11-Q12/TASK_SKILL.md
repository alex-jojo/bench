# Submit Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify pre-existing Preview/print readiness through inspection, then execute submission workflow for a work order requiring `preview_ready` and `print_ready`.

## Possible Strategies
1. Confirm `preview_ready` and `print_ready` are in `available_outputs` via inspection
2. Execute `submit_installation` when required_output criteria are met

## Retrieved Lessons
- **Dependency Validation**: Use `inspect` to confirm component readiness (from `dependency-cu11-cu11-r06`, `dependency-cu11-cu11-r09`)
- **State Verification**: Check `available_outputs` before submission (from `install-runtime`)
- **Submission Safeguards**: Only submit when all required outputs are confirmed (from `dependency-cu11-cu11-r01`)

## Execution Checklist
1. **Inspect Current State**  
   Use `inspect` to verify:  
   - `preview_ready` is in `available_outputs`  
   - `print_ready` is in `available_outputs`  
   - No missing prerequisites for required outputs  

2. **Execute Submission**  
   If both components are confirmed ready:  
   - Use `submit_installation` tool to finalize the work order  

## Cautions
- **Pre-Installation Assumption**: Requires `preview_ready` and `print_ready` to already be in `available_outputs` (as per starting_stock)  
- **No Redundant Actions**: Does not install components - only submits when prerequisites are met  
- **Failure Mode**: If either component is missing, submission will fail - requires rechecking `available_outputs`  

Current observations and environment feedback always override this skill.