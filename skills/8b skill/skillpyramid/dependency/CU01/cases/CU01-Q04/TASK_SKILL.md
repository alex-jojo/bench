# Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component to fulfill the target output and submit the completed workstation.

## Possible Strategies
1. Verify `runtime_ready` is available (already in starting_stock)
2. Install `print_ready` using `install_print`
3. Submit installation when `print_ready` is confirmed

## Retrieved Lessons
- **runtime-installation**: Requires `runtime_ready` as foundational prerequisite (already satisfied)
- **dependency-cu01-cu01-r14**: Direct `print_ready` installation is valid when `runtime_ready` is present

## Execution Checklist
- [ ] Inspect available_outputs to confirm `runtime_ready` is present (already in starting_stock)
- [ ] Execute `install_print` to produce `print_ready`
- [ ] Verify `print_ready` is in available_outputs via `inspect`
- [ ] Submit installation using `submit_installation` when all required outputs are ready

## Cautions
- No additional components needed since `runtime_ready` is already available
- Avoid installing unrelated components (e.g., `export`, `font`) to prevent voiding the image
- Confirm `print_ready` is in available_outputs before submission

Current observations and environment feedback always override this skill.