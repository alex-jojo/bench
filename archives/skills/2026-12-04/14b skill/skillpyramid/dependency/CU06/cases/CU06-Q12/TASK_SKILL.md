# Preview and Print Submission Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify that required outputs (preview_ready and print_ready) are already present in starting_stock and submit immediately without installing additional components.

## Possible Strategies
1. Confirm that required outputs are already present in starting_stock
2. Submit immediately using submit_installation without installing new components

## Retrieved Lessons
- From "sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation": When required outputs are already present, submission should be executed immediately without additional installations
- From "dependency-cu06-cu06-r20": Always inspect starting_stock to confirm pre-existing outputs before taking any action

## Execution Checklist
1. Use inspect to verify that preview_ready and print_ready are in available_outputs
2. Confirm that no additional components need installation (since required outputs are already present)
3. Execute submit_installation to complete the work order

## Cautions
- Installing additional components when required outputs are already satisfied will void the image
- Always verify starting_stock contents before taking any action
- Prioritize submission over unnecessary installations to minimize calls

Current observations and environment feedback always override this skill.