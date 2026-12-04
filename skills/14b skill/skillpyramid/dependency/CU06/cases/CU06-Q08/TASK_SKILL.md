# Export and Print Installation Optimization

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component-installation-optimization for delivering a workstation with Export and Print components ready for use.

## Possible Strategies
Install only the missing Export and Print components in sequence, leveraging existing pre-installed dependencies (font, glyph, layout, raster, runtime, text), then submit immediately upon completion. Prioritize resource efficiency by avoiding redundant installations and ensuring work units are sufficient.

## Retrieved Lessons
- **Sequential Prerequisite Fulfillment** (sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation): Install dependencies in sequence and submit immediately when required outputs are achieved.
- **Print Prerequisites Validation** (dependency-cu06-cu06-r14): Print requires untested prerequisites (likely layout or raster) that may already be satisfied by starting_stock.
- **Resource-Efficient Sequence** (dependency-cu06-cu06-r20): Minimize calls by installing only necessary components and reusing existing outputs.

## Execution Checklist
1. **Inspect** to confirm current `available_outputs` (should show export_ready and print_ready as missing).
2. **Install Export** using `install_export` if export_ready is not present.
3. **Install Print** using `install_print` if print_ready is not present.
4. **Submit** via `submit_installation` only when both export_ready and print_ready are confirmed in `available_outputs`.

## Cautions
- Avoid redundant installations of already-present components (font, glyph, layout, raster, runtime, text).
- Ensure work units are sufficient for required installations (11 units available, 2 needed for Export and Print).
- Submit immediately after final component installation to minimize calls.
- Do not assume dependencies between Export and Print components; verify prerequisites via inspection if failures occur.

Current observations and environment feedback always override this skill.