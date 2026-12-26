# Preview and Print Validation & Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component validation and submission for workstations where required outputs (preview_ready AND print_ready) are already present in starting_stock

## Possible Strategies
Confirm required outputs are present in starting_stock, avoid redundant installations, and submit directly since prerequisites are already satisfied

## Retrieved Lessons
- component-installation-dependency-validation-and-ordering: Validate dependencies without voiding the image by reusing existing outputs
- dependency-cu01-cu01-r06: Confirm glyph and font prerequisites are already satisfied in starting_stock
- dependency-cu01-cu01-r17: Screen component readiness validation pattern confirms outputs in starting_stock are valid

## Execution Checklist
1. Use `inspect` to verify available_outputs contains preview_ready and print_ready from starting_stock
2. Confirm no missing dependencies by checking episode_completed_operations for any failed installations
3. Execute `submit_installation` immediately when both required outputs are confirmed ready

## Cautions
- Avoid installing components already present in starting_stock which would void the image
- Do not assume hidden dependencies exist when required_output is explicitly stated as ready
- Never install components with unmet prerequisites (avoids voiding the image)
- Submit immediately after verification to minimize calls

Current observations and environment feedback always override this skill.