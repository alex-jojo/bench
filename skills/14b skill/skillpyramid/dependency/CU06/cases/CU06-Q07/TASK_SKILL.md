# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components (`export_ready` AND `print_ready`) on a workstation with minimal calls, ensuring no prerequisites are violated.

## Possible Strategies
1. Validate dependencies via inspection first
2. Install Export component using `install_export`
3. Install Print component using `install_print`
4. Submit when both required outputs are ready

## Retrieved Lessons
- Use dependency validation patterns from similar component installations (e.g., `dependency-cu06-cu06-r02` for Export and `dependency-cu06-cu06-r13` for Print)
- Follow sequential installation order to avoid prerequisite errors
- Submit immediately when both required outputs are ready

## Execution Checklist
1. Use `inspect` to confirm no components are already ready and verify available resources
2. Install Export component with `install_export` (costs 1 call and 1 work unit)
3. Install Print component with `install_print` (costs 1 call and 1 work unit)
4. Use `submit_installation` when both `export_ready` and `print_ready` appear in available_outputs

## Cautions
- Never install a component that would trigger "missing_processing_prerequisite" errors
- Avoid reinstalling components that are already ready
- Submit only when both required outputs are explicitly ready
- If any installation fails, the work order is voided and must be restarted

Current observations and environment feedback always override this skill.