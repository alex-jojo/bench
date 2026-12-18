# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to achieve `export_ready` and `print_ready` outputs, then submit the completed workstation.

## Possible Strategies
1. Validate no existing components via inspection
2. Install Export component using prerequisite validation
3. Install Print component using prerequisite validation
4. Confirm both outputs are available
5. Submit completed installation

## Retrieved Lessons
- Use `inspect` to confirm no existing components (starting_stock is empty)
- Reuse `component-installation-prerequisite-validation` for both installations
- Install components in parallel when no dependencies exist
- Submit only when both required outputs are confirmed

## Execution Checklist
1. **Inspect Initial State**: 
   - Use `inspect` to verify `available_outputs` is empty and no prerequisites exist
   - Confirm `work_units` ≥ 2 (11 available) and `remaining_calls` ≥ 2 (13 available)

2. **Install Export Component**: 
   - Execute `install_export` to produce `export_ready`
   - Validate prerequisites using `component-installation-prerequisite-validation` for `install_export`
   - Consume 1 work unit

3. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - Validate prerequisites using `component-installation-prerequisite-validation` for `install_print`
   - Consume 1 work unit

4. **Verify Completion**: 
   - Confirm `export_ready` and `print_ready` are in `available_outputs`
   - Ensure no missing_processing_prerequisite errors

5. **Submit Installation**: 
   - Execute `submit_installation` when both required outputs are confirmed
   - Consume 1 call (total calls used: 3/13)

## Cautions
- Installing with missing prerequisites voids the image (starting_stock is empty so this shouldn't apply)
- Work units are limited (11 available; 2 used for installations)
- No redundant installations - only install explicitly required components
- Submission requires both outputs to be ready
Current observations and environment feedback always override this skill.