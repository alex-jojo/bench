# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:activate_joint` by leveraging pre-existing `treated_core` and `calibrated_fixture` stock, then submit via `finish_work_order`.

## Possible Strategies
1. Confirm `treated_core` and `calibrated_fixture` are available in starting stock
2. Execute `activate_joint` to produce required output
3. Submit completed output for acceptance

## Retrieved Lessons
- **dependency-w03-r06**: Use pre-existing calibrated fixture stock directly without recalibration
- **dependency-w03-r02**: Leverage existing treated core stock to bypass core-forming steps
- **dependency-w03-r18**: Ensure all required outputs (only `activate_joint` here) are complete before submission

## Execution Checklist
- [ ] Inspect available_outputs to confirm `treated_core` and `calibrated_fixture` are present
- [ ] Execute `activate_joint` (requires both inputs)
- [ ] Use `finish_work_order` to submit completed `output:activate_joint`

## Cautions
- Activation fails if either input is missing (confirmed by starting stock)
- No additional processing needed due to pre-existing stock
- Submission requires complete target output (only `activate_joint` required here)

Current observations and environment feedback always override this skill.