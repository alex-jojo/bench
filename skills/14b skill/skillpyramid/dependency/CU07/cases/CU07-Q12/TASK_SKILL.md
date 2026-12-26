# Preview and Print Installation Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component readiness verification for Preview and Print outputs in a pre-configured work order

## Possible Strategies
Leverage existing component readiness in starting_stock to avoid redundant installations and directly submit when required outputs are confirmed

## Retrieved Lessons
- dependency-cu07-cu07-r11: Confirms preview_ready status validation through sequence management principles
- dependency-cu07-cu07-r14: Validates print_ready status through sequence management verification
- dependency-cu07-cu07-r07: Demonstrates proper sequence validation methodology for component installation

## Execution Checklist
1. Use inspect tool to confirm preview_ready and print_ready are in available_outputs
2. Verify no missing dependencies for required_output (preview_ready AND print_ready)
3. Execute submit_installation when both required outputs are confirmed

## Cautions
- Do not install additional components when required outputs are already present in starting_stock (would waste work_units and void image)
- Always verify starting_stock before executing installations
- Confirm no unmet prerequisites through sequence validation before submission

Current observations and environment feedback always override this skill.