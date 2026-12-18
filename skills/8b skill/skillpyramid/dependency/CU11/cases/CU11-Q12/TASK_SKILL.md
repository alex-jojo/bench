# Confirm Preview and Print Readiness Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that `preview_ready` and `print_ready` are present in starting_stock and submit the installation without additional component installations.

## Possible Strategies
1. Inspect available_outputs to confirm `preview_ready` and `print_ready` are present
2. Validate no missing prerequisites for required_output
3. Submit installation when all requested outputs are confirmed ready

## Retrieved Lessons
- Use `inspect` to verify component presence in starting_stock
- Avoid installing components already in starting_stock to prevent image voidance
- Submission requires explicit confirmation of all requested outputs

## Execution Checklist
- [ ] Use `inspect` to confirm `preview_ready` and `print_ready` are in available_outputs
- [ ] Verify no missing prerequisites for required_output (already satisfied by starting_stock)
- [ ] Execute `submit_installation` when both outputs are confirmed ready

## Cautions
- Do not install any components already present in starting_stock
- Ensure no missing prerequisites for required_output (already satisfied)
- Submission must occur only when both `preview_ready` and `print_ready` are confirmed

Current observations and environment feedback always override this skill.