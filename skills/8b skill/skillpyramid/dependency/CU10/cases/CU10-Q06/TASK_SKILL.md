# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export, Preview, and Print components to meet the target output requirements, leveraging existing runtime readiness from starting_stock.

## Possible Strategies
1. Verify runtime_ready is available (already in starting_stock)
2. Install export_ready, preview_ready, and print_ready in parallel where possible
3. Submit when all required outputs are ready

## Retrieved Lessons
- **Runtime Prerequisite**: All three components require runtime_ready, which is already available
- **Independent Installations**: Components can be reordered as long as prerequisites are met
- **Single-Use Constraint**: Installing with missing prerequisites voids the image

## Execution Checklist
1. **Verify Starting Stock**:
   - Confirm font_ready, glyph_ready, runtime_ready are present (from starting_stock)
   - Check no duplicate installations of already available components

2. **Install Export Component**:
   - Execute `install_export` to produce export_ready
   - Confirm export_ready appears in available_outputs

3. **Install Preview Component**:
   - Execute `install_preview` to produce preview_ready
   - Confirm preview_ready appears in available_outputs

4. **Install Print Component**:
   - Execute `install_print` to produce print_ready
   - Confirm print_ready appears in available_outputs

5. **Submit Installation**:
   - Call `submit_installation` when all required outputs (export_ready, preview_ready, print_ready) are present
   - Verify remaining_work_units ≥ 0 before submission

## Cautions
- **Prerequisite Check**: Ensure runtime_ready is present before installing any dependent components
- **Work Unit Monitoring**: Track remaining_work_units after each installation (starts at 11, consumes 1 per installation)
- **No Duplicate Installations**: Avoid reinstalling components already in starting_stock
- **Order Flexibility**: While components can be reordered, install runtime_ready first if dependencies change
- **Submission Requirement**: Only submit when all requested outputs (export_ready, preview_ready, print_ready) are explicitly confirmed in available_outputs

Current observations and environment feedback always override this skill.