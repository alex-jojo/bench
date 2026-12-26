# Preview and Print Verification Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify component readiness for a workstation delivery task where Preview and Print are already present in the starting_stock

## Possible Strategies
1. Confirm existing readiness through inspection
2. Avoid installing components already marked as ready
3. Execute submission when both required outputs are confirmed

## Retrieved Lessons
- From component-installation-dependency-management: Reuse existing outputs in starting_stock to avoid redundant installations and validate all required outputs before submission
- From dependency-cu04-cu04-r13: Print installation may require sequential dependencies, but these are already satisfied if present in starting_stock

## Execution Checklist
1. Use `inspect` to confirm "preview_ready" and "print_ready" are in available_outputs
2. Verify no conflicting installations are needed (no components to install)
3. Execute `submit_installation` when both required outputs are confirmed

## Cautions
- Never install components that are already marked as ready in starting_stock (would void the image)
- Ensure submission only occurs when both preview_ready and print_ready are explicitly confirmed
- Avoid unnecessary installations that could trigger dependency conflicts

Current observations and environment feedback always override this skill.