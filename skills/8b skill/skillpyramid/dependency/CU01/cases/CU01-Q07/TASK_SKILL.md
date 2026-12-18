# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components to meet the target output requirements within resource constraints.

## Possible Strategies
1. Directly install `install_export` and `install_print` as they are the only required outputs
2. Verify no prerequisites are missing for these components
3. Submit installation once both required outputs are available

## Retrieved Lessons
- **dependency-cu01-cu01-r14**: Focus on installing `install_print` directly for required output
- **dependency-cu01-cu01-r08**: Avoid unnecessary installations to conserve work units
- **dependency-cu01-cu01-r01**: Use sequential installation for export readiness when needed

## Execution Checklist
- [ ] **Check available_outputs** contains neither `export_ready` nor `print_ready` using `inspect`
- [ ] **Install Export** using `install_export` (produces `export_ready`)
- [ ] **Install Print** using `install_print` (produces `print_ready`)
- [ ] **Verify** both `export_ready` and `print_ready` are in `available_outputs`
- [ ] **Submit installation** using `submit_installation` when all required outputs are ready

## Cautions
- Installing duplicate components will void the image
- Consume only 2 of 11 work units for installations
- Complete within 3 of 13 allowed calls
- Ensure no missing prerequisites for `install_export` or `install_print`
- Submission is final and irreversible

Current observations and environment feedback always override this skill.