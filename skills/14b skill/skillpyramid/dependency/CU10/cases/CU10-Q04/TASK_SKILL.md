# Print Installation Dependency Chain

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install print_ready component with verified dependencies for workstation delivery

## Possible Strategies
Verify dependencies through inspection, install Print component when prerequisites are satisfied, and submit upon achieving print_ready

## Retrieved Lessons
- **dependency-cu10-cu10-r13**: Confirmed that Print installation requires prerequisite verification to avoid image voiding
- **prerequisite-verification-sequence**: Established that dependencies must be explicitly verified before installation
- **dependency-cu10-cu10-r05**: Demonstrated that component installation sequences require verified dependencies (e.g., Runtime before Glyph)

## Execution Checklist
1. Use `inspect` to confirm available_outputs contains: 
   - font_ready
   - glyph_ready
   - raster_ready
   - runtime_ready
   - text_ready
   (These are confirmed in starting_stock but must be re-verified per rules)

2. Verify no conflicting installations exist in episode_completed_operations

3. Execute `install_print` only if:
   - All required prerequisites (raster_ready, runtime_ready) are confirmed
   - No redundant installations are attempted
   - Work units ≥ 1 (11 available initially)

4. After successful `install_print`, use `submit_installation` when:
   - print_ready appears in available_outputs
   - No image-voiding conditions were triggered
   - All required outputs are confirmed ready

## Cautions
- Installation is single-use and voids the image if prerequisites are missing
- Must manage work_units efficiently (only 11 available)
- Cannot assume dependencies exist without explicit verification
- Submit only when all required outputs are confirmed ready
- Avoid installing components already present in available_outputs

Current observations and environment feedback always override this skill.