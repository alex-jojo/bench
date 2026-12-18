# Confirm and Submit Preview/Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that Preview and Print components are already available in the starting stock and submit the installation when confirmed.

## Possible Strategies
1. Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`
2. Submit the installation immediately since both required outputs are already present in starting_stock

## Retrieved Lessons
- **sequential-component-installation**: Confirmed that core components like `preview_ready` and `print_ready` are already in starting_stock, eliminating the need for installation
- **dependency-cu08-cu08-r14**: Validated that `print_ready` depends on foundational components which are already available
- **dependency-cu08-cu08-r11**: Confirmed `preview_ready` is achievable through core component installation sequence already satisfied in starting_stock

## Execution Checklist
- [ ] **Inspect** available_outputs to verify `preview_ready` and `print_ready` are present (required by task_instruction)
- [ ] **Submit_installation** when both required outputs are confirmed in available_outputs

## Cautions
- Assumes required outputs are already in starting_stock as per task_instruction
- No installation steps needed since components are pre-installed
- Submission is valid only when both `preview_ready` and `print_ready` are confirmed in available_outputs

Current observations and environment feedback always override this skill.