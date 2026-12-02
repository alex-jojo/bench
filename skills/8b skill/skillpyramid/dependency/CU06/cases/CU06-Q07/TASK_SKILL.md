# Export and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components to achieve `export_ready` and `print_ready` outputs when no prerequisites exist in starting_stock.

## Possible Strategies
1. Validate initial state using `inspect` to confirm no prerequisites are missing
2. Install Export component to produce `export_ready`
3. Install Print component to produce `print_ready`
4. Submit installation when both outputs are available

## Retrieved Lessons
- Use `inspect` to confirm no prerequisites are missing despite starting_stock having no components
- Track work units (11 available) for installation steps
- Submit only when both required outputs are present in `available_outputs`

## Execution Checklist
- [ ] **Initial Inspection**: Use `inspect` to verify `available_outputs` is empty and no prerequisites exist
- [ ] **Install Export**: Execute `install_export` to produce `export_ready` (consumes 1 work unit)
- [ ] **Install Print**: Execute `install_print` to produce `print_ready` (consumes 1 work unit)
- [ ] **Submission**: Use `submit_installation` when both `export_ready` and `print_ready` are in `available_outputs`

## Cautions
- Installing components with missing prerequisites voids the image (not applicable here as starting_stock is empty)
- Work units are limited (11 available); ensure installation steps complete within remaining calls
- Submission fails if either required output is missing from `available_outputs`

Current observations and environment feedback always override this skill.