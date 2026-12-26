# Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print` component to produce `print_ready` output when the workstation requires it, leveraging existing `runtime_ready` prerequisite.

## Possible Strategies
1. Confirm `print_ready` is not already available in `available_outputs`
2. Install `print` component using `install_print` tool
3. Submit the completed workstation with `print_ready` output

## Retrieved Lessons
- **runtime-installation**: Confirms `runtime_ready` is prerequisite for `print_ready` (already available in starting stock)
- **dependency-cu05-cu05-r14**: Establishes that `runtime_ready` must be confirmed before installing `print_ready`
- **dependency-cu05-cu05-r05**: Demonstrates prerequisite validation pattern for critical components

## Execution Checklist
1. **Inspect Initial State**: 
   - Use `inspect` to confirm `print_ready` is not in `available_outputs`
   - Verify `runtime_ready` is present (from starting stock)
   - Check remaining work units (11 available)

2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - This consumes 1 work unit (remaining calls: 12)
   - Verify `print_ready` appears in `available_outputs` after installation

3. **Submit Installation**: 
   - Use `submit_installation` when all requested outputs (`print_ready`) are ready
   - This ends the work order

## Cautions
- Ensure no other missing prerequisites exist before installation (confirmed by starting stock)
- Verify `available_outputs` after each action to avoid irreversible failures
- Do not install `print` if `runtime_ready` is not confirmed (already satisfied)
- Monitor remaining calls (13 total, 12 remaining after installation)
- Submission requires all requested outputs to be ready

Current observations and environment feedback always override this skill.