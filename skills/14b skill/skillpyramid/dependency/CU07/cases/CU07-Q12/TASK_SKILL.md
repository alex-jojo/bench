# Preview and Print Validation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component-validation-submission for workstations where preview_ready and print_ready are already present in starting_stock

## Possible Strategies
Verify existing readiness through inspection, avoid unnecessary installations, and submit when criteria are met

## Retrieved Lessons
- component-installation-sequencing-with-prerequisite-validation: Emphasizes validation before installation attempts
- dependency-cu07-cu07-r11: Highlights importance of checking existing readiness states
- dependency-cu07-cu07-r13: Demonstrates print component validation patterns

## Execution Checklist
1. Use `inspect` to confirm preview_ready and print_ready are present in available_outputs
2. Validate no conflicting installations are needed (no components require reinstallation)
3. Execute `submit_installation` when both required outputs are confirmed

## Cautions
- Avoid installing components that are already marked as ready in starting_stock
- Do not assume missing components need installation if starting_stock indicates they're already present
- Verify through inspection before submission to prevent voiding the image

Current observations and environment feedback always override this skill.