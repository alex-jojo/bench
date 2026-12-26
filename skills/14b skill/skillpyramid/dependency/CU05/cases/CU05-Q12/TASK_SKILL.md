# Preview and Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify component readiness for a work order requiring preview_ready AND print_ready when these outputs are already present in starting_stock

## Possible Strategies
1. Use inspect to confirm existing component readiness
2. Skip all installation steps since required outputs are already present
3. Submit immediately when verification is complete

## Retrieved Lessons
- component-installation-dependency-management: Avoid installing already-ready components to prevent image voiding
- dependency-cu05-cu05-r13: Verify component readiness before installation attempts
- dependency-cu05-cu05-r14: Confirm Print component prerequisites are already satisfied

## Execution Checklist
1. Execute `inspect` to read available_outputs and confirm:
   - preview_ready is present in starting_stock
   - print_ready is present in starting_stock
2. Validate that no installation steps are needed since required outputs are already available
3. Execute `submit_installation` when both preview_ready and print_ready are confirmed

## Cautions
- Installing components that are already ready will void the image
- Must verify through inspection before any installation attempts
- Submission should only occur when both preview_ready and print_ready are confirmed ready
- Never install components that are already present in starting_stock

Current observations and environment feedback always override this skill.