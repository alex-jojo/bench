# Preview Installation Dependency Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for Preview when layout_ready is present in starting_stock.

## Possible Strategies
Validate that layout_ready is present in starting_stock, install Preview if missing, and submit when preview_ready is achieved without voiding the work image.

## Retrieved Lessons
- **component-installation-dependency-validation-and-ordering**: Confirms that Preview installation requires layout_ready as a prerequisite.
- **dependency-cu01-cu01-r12**: Establishes that layout_ready must be present before attempting Preview installation to avoid irreversible failure.

## Execution Checklist
1. **Inspect** available_outputs to confirm layout_ready is present in starting_stock.
2. If preview_ready is not already present, execute **install_preview** to add it to available_outputs.
3. **Submit_installation** when preview_ready is confirmed in available_outputs.

## Cautions
- Do not install Preview if layout_ready is missing (would void the image).
- Avoid installing unnecessary components beyond Preview.
- Ensure work_units are sufficient for installation (minimum 1 required).
- Submit immediately after achieving preview_ready to minimize calls.

Current observations and environment feedback always override this skill.