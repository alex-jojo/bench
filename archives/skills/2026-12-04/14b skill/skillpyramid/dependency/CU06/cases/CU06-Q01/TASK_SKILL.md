# Export and Preview Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for a workstation requiring export_ready AND preview_ready outputs, leveraging existing runtime and text components.

## Possible Strategies
Follow sequential prerequisite fulfillment pattern: 
1. Verify current state via inspect
2. Install missing components in logical order
3. Submit immediately upon achieving required outputs

## Retrieved Lessons
- From "sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation": Install only necessary components in sequence and submit immediately when required outputs are achieved.
- From "component-installation-dependency-chain": Verify prerequisites through available_outputs before installation attempts.
- From "dependency-cu06-cu06-r20": Prioritize resource efficiency by avoiding redundant installations.

## Execution Checklist
1. **Verify current state** (0 calls):
   - Use `inspect` to confirm available_outputs contains: font_ready, glyph_ready, runtime_ready, text_ready (from starting_stock)
   - Confirm required_output (export_ready AND preview_ready) are NOT present

2. **Install Export component** (1 call, 1 work unit):
   - Execute `install_export` only if export_ready is NOT in available_outputs
   - Verify export_ready appears in available_outputs after installation

3. **Install Preview component** (1 call, 1 work unit):
   - Execute `install_preview` only if preview_ready is NOT in available_outputs
   - Verify preview_ready appears in available_outputs after installation

4. **Submit installation** (1 call):
   - Use `submit_installation` when both export_ready AND preview_ready are confirmed in available_outputs
   - Ensure no work units are consumed during submission

## Cautions
- Do not install components already present in starting_stock (font, glyph, runtime, text)
- Verify work_units availability before installation attempts (minimum 2 units required for this task)
- Submit immediately after achieving required_output to minimize calls
- Avoid installing components with unmet prerequisites (may void image)
- Do not install components not required for the target output (e.g., PDF, Print, Raster)

Current observations and environment feedback always override this skill.