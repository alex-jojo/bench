# Print Installation Dependency Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation validation for achieving print_ready when glyph_ready, raster_ready, and runtime_ready are already present in the starting_stock.

## Possible Strategies
1. Confirm existing components meet Print prerequisites
2. Install Print directly if no missing dependencies
3. Submit when print_ready is achieved with minimal calls

## Retrieved Lessons
- From "component-installation-dependency-validation-and-ordering": Always validate dependencies before installation to avoid irreversible failures
- From "dependency-cu01-cu01-r14": Print may require only runtime_ready as a prerequisite when starting_stock contains necessary components
- From "dependency-cu01-cu01-r06": Confirm glyph_ready and raster_ready are already present in starting_stock

## Execution Checklist
1. Use inspect to confirm available_outputs contains glyph_ready, raster_ready, and runtime_ready from starting_stock
2. Verify no additional prerequisites are required for install_print (based on observed success in dependency-cu01-cu01-r14)
3. Execute install_print to produce print_ready
4. Use submit_installation when print_ready is confirmed in available_outputs

## Cautions
- Ensure no unlisted prerequisites for Print exist beyond runtime_ready
- Avoid installing redundant components already present in starting_stock
- Confirm runtime_ready is sufficient for Print installation based on observed success patterns
- Never install components with unmet prerequisites (avoids voiding the image)

Current observations and environment feedback always override this skill.