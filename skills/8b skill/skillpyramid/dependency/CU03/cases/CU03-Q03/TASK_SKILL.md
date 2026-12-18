# Print Readiness Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the `print_ready` component and submit the work order when all required outputs are installed, using shared prerequisite validation logic.

## Possible Strategies
1. Validate prerequisites using `inspect` to confirm `glyph_ready` and `runtime_ready` are present
2. Install the `print_ready` component using `install_print`
3. Submit the installation when `print_ready` is confirmed in `available_outputs`

## Retrieved Lessons
- **Prerequisite Validation**: Always inspect `available_outputs` before installation to avoid irreversible failures (from `component-installation-prerequisite-validation`)
- **Single-Use Rule**: Installing with missing prerequisites voids the image (from `dependency-cu03-cu03-r05`)
- **Direct Installation**: Install only components explicitly required for `print_ready` (from `dependency-cu03-cu03-r05`)

## Execution Checklist
1. **Inspect Available Outputs**: 
   - Confirm `glyph_ready` and `runtime_ready` are in `available_outputs` from starting_stock
   - Check remaining work units (11 available)
2. **Install Print Component**: 
   - Execute `install_print` to produce `print_ready`
   - Verify installation succeeds without prerequisite violations
3. **Submit Installation**: 
   - Use `submit_installation` when `print_ready` is confirmed in `available_outputs`
   - Ensure no missing_processing_prerequisite errors exist

## Cautions
- Installing with missing prerequisites (e.g., if `glyph_ready`/`runtime_ready` were removed) will void the image
- Work units are limited (11 available); avoid unnecessary actions
- Only install components explicitly required for `print_ready` (no additional installations needed)
- Submission ends the order, so ensure all required outputs are ready before final step

Current observations and environment feedback always override this skill.