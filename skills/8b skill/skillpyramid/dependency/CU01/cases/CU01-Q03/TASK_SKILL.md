# Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component to fulfill the target output requirement while adhering to prerequisite constraints and resource limitations.

## Possible Strategies
1. Verify `print_ready` availability via inspection
2. Install `print_ready` directly if not available (no additional dependencies required)
3. Submit installation when `print_ready` is confirmed

## Retrieved Lessons
- **Runtime Foundation**: Requires `runtime_ready` (already present in starting_stock) as a foundational prerequisite
- **Direct Installation**: No additional dependencies beyond `runtime_ready` are needed for `print_ready`
- **Efficient Use**: Prioritize direct installation to conserve work_units and calls

## Execution Checklist
1. **Inspect Initial State**: 
   - Confirm `print_ready` is not in `available_outputs`
   - Verify `runtime_ready` is present (already confirmed in starting_stock)

2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - Consumes 1 work_unit (remaining: 10)
   - Costs 1 call (remaining: 12)

3. **Final Verification**: 
   - Confirm `print_ready` appears in `available_outputs` via `inspect`
   - Ensure no irreversible failures (e.g., `candidate_void`)

4. **Submit Installation**: 
   - Execute `submit_installation` when all requested outputs are ready
   - Costs 0 work_units
   - Ends the work order

## Cautions
- **Prerequisite Dependency**: Always verify `runtime_ready` presence before installing `print_ready`
- **Single-Use Constraint**: Installing `print_ready` again after successful completion voids the image
- **Resource Management**: Prioritize direct installation to preserve work_units for potential future steps
- **Submission Requirement**: Submission is mandatory and final - only execute when all requested outputs are confirmed ready

Current observations and environment feedback always override this skill.