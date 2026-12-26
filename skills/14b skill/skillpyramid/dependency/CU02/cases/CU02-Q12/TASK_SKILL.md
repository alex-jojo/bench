# Preview and Print Validation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate that Preview and Print components are already present in the starting_stock and submit the work order without requiring additional installations.

## Possible Strategies
Verify required outputs (preview_ready AND print_ready) exist in starting_stock via inspection, then submit without installations since prerequisites are already satisfied.

## Retrieved Lessons
- runtime-installation-prerequisite: Confirms Runtime is already installed as a base dependency
- dependency-cu02-cu02-r08: Shows Layout is already present in starting_stock
- dependency-cu02-cu02-r18: Indicates Screen is already available in starting_stock

## Execution Checklist
1. Use `inspect` to confirm preview_ready and print_ready are present in available_outputs
2. If both are present, execute `submit_installation` to complete the work order
3. Avoid any installation attempts as they would void the image

## Cautions
Installing components already present in starting_stock will void the image. Always validate via inspect before any installation attempts. The required outputs are already satisfied by the starting_stock configuration.

Current observations and environment feedback always override this skill.