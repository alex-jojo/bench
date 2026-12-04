# Verify-and-Submit Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verification and submission when required outputs (preview_ready AND print_ready) are already present in starting_stock.

## Possible Strategies
Confirm that preview_ready and print_ready are already in available_outputs from starting_stock, then submit without performing unnecessary installations.

## Retrieved Lessons
- **dependency-cu09-cu09-r08** ("Submit Immediately After Required Output is Ready"): Confirms that submission is valid when required outputs are already present in available_outputs.
- **sequential-component-installation-pattern**: Establishes that no sequential dependencies exist for preview_ready or print_ready when they are already in starting_stock.

## Execution Checklist
1. Use `inspect` to verify that `preview_ready` and `print_ready` are present in `available_outputs` (as asserted by starting_stock).
2. If both outputs are confirmed, execute `submit_installation` to complete the work order.

## Cautions
- Do not attempt to reinstall `preview_ready` or `print_ready` as they are already marked as ready in starting_stock. This would void the image.
- Trust the starting_stock assertion unless inspection reveals a contradiction (e.g., outputs missing due to environmental changes).
- Avoid installing unrelated components, as this wastes work units and may introduce untested dependencies.

Current observations and environment feedback always override this skill.