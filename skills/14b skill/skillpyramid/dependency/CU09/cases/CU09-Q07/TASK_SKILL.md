# Export and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on a workstation with minimal calls while adhering to single-use installation constraints.

## Possible Strategies
Install required components in sequence using supplier-locked tools, verify readiness through inspection, and submit when all required outputs are ready. Prioritize immediate submission once required outputs are confirmed to avoid resource waste.

## Retrieved Lessons
- **sequential-component-installation-pattern**: General approach for ordered component installation with verification.
- **dependency-cu09-cu09-r08**: Emphasizes immediate submission after required outputs are ready.
- **dependency-cu09-cu09-r14**: Highlights analysis of print component dependencies (though dependencies are not explicitly defined in this task).

## Execution Checklist
1. **Inspect** the current state to confirm no outputs are ready (starting_stock is empty).
2. **Install Export** component if not already ready (only one installation attempt allowed).
3. **Install Print** component if not already ready (only one installation attempt allowed).
4. **Inspect** again to confirm both `export_ready` and `print_ready` are in `available_outputs`.
5. **Submit** using `submit_installation` when both required outputs are ready.

## Cautions
- Installing components that are already ready will void the image.
- Must use `inspect` before installation attempts to avoid redundant operations.
- Work units are limited (11 available) and each installation consumes one.
- Submission must only occur when both required outputs are explicitly ready.
- If any installation fails due to missing prerequisites, the image is voided and the task must restart.

Current observations and environment feedback always override this skill.