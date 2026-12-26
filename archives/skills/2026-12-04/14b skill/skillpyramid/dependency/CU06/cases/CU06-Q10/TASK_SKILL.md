# Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation when preview_ready is the sole missing required output.

## Possible Strategies
Directly install the Preview component since it is the only missing output and no dependencies are listed in the starting_stock. Submit immediately after installation to minimize calls.

## Retrieved Lessons
- From "sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation": When installing a single missing component with no listed dependencies, install it directly and submit immediately.
- From "dependency-cu06-cu06-r20": Efficiently use work units and calls by avoiding unnecessary installations or inspections.

## Execution Checklist
1. Confirm preview_ready is not already in available_outputs (based on starting_stock).
2. Execute install_preview to produce preview_ready.
3. Verify preview_ready is in available_outputs.
4. Submit using submit_installation to complete the work order.

## Cautions
- Do not install unnecessary components like Print or Raster, which may have untested dependencies.
- Ensure Preview has no hidden prerequisites not listed in starting_stock (e.g., layout_ready or export_ready).
- Avoid multiple inspection calls to conserve work units.

Current observations and environment feedback always override this skill.