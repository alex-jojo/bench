# Preview and Print Workstation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify `preview_ready` and `print_ready` are available in the image and submit the workstation when requirements are satisfied.

## Possible Strategies
1. Confirm target components are already present in starting_stock
2. Validate no missing prerequisites through inspection
3. Submit installation when requirements are met

## Retrieved Lessons
- Use `inspect` to verify component availability from starting_stock
- Avoid installing already-present components to prevent image voidance
- Submit only when all required outputs are confirmed available

## Execution Checklist
- [ ] Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`
- [ ] Verify no missing prerequisites for target components
- [ ] Execute `submit_installation` when both required outputs are confirmed available

## Cautions
- Do not install components already present in starting_stock
- Ensure submission only occurs when all required outputs are confirmed available
- Avoid attempting installations with missing prerequisites

Current observations and environment feedback always override this skill.