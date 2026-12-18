# Preview and Print Workstation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the workstation for delivery when Preview and Print components are already ready in the starting stock.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are present in `available_outputs` using `inspect`.
2. Submit the installation directly since no components need installation.

## Retrieved Lessons
- **Dependency Verification**: Use `inspect` to confirm required outputs are present (from `dependency-cu10-cu10-r12`).
- **Submission Protocol**: Finalize the order with `submit_installation` when all required outputs are confirmed (from `dependency-cu10-cu10-r13`).
- **No Installation Needed**: Avoid unnecessary steps since starting_stock already includes `preview_ready` and `print_ready` (from `install-runtime`).

## Execution Checklist
- **Step 1**: Use `inspect` to verify `preview_ready` and `print_ready` are in `available_outputs`.  
- **Step 2**: Call `submit_installation` to finalize the work order.  

## Cautions
- Assumes `preview_ready` and `print_ready` are correctly listed in `starting_stock`; verify with `inspect` to avoid errors.  
- No work units are consumed during inspection or submission.  
- No installation steps are required since both outputs are pre-ready.  

Current observations and environment feedback always override this skill.