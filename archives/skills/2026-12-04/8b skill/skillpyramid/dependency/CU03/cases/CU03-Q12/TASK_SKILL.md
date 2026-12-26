# Preview and Print Direct Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that preview_ready and print_ready are already available in starting_stock and submit the installation immediately since no components need to be installed.

## Possible Strategies
- Direct submission strategy since both required outputs are already present in starting_stock
- Confirm availability through inspection before submission

## Retrieved Lessons
- dependency-cu03-cu03-r13: Validate print_ready existence before installation (even though it's already present)
- dependency-cu03-cu03-r11: Confirm shared prerequisites (runtime/glyph) are already present in starting_stock
- dependency-cu03-cu03-r06: Avoid installing components that are already ready to prevent image voidance

## Execution Checklist
1. Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`:
   - Check `available_outputs` contains `preview_ready` and `print_ready`
   - Verify no missing prerequisites for these components
2. Submit installation using `submit_installation` when both required outputs are confirmed

## Cautions
- Do not attempt to install preview_ready or print_ready components since they are already in starting_stock
- Ensure no other components need to be installed that might void the image
- Verify inspection confirms both required outputs are available before submission

Current observations and environment feedback always override this skill.