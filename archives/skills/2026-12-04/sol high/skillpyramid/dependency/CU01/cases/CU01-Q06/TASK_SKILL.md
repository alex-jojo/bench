# Plan Shared Installation Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver every requested output on the original work image. Reuse ready components, install each missing shared prerequisite once, and reserve one call for submission.

## Possible Strategies
Work backward from all requested outputs. Use applicable prerequisite rules when available; otherwise, use verified routes as evidence of sufficient states, not as proof that every preceding step is necessary. Skip outputs already ready, merge overlapping routes, and preserve the demonstrated order unless the rules or other evidence support a different one.

If any requested output lacks a supported route, keep that gap explicit. A plan for Export and Print is not a plan for Export, Preview, and Print.

## Retrieved Lessons
- **Export:** A verified empty-stock route installed Runtime → Glyph → Font → Text → Layout → PDF → Export and was accepted. With Runtime, Glyph, and Font supplied, the supported remaining route is Text → Layout → PDF → Export. A separate Export attempt with only Runtime, Glyph, and Raster ready voided the image; that failure did not identify the missing prerequisite.
- **Print:** A verified empty-stock route installed Runtime → Glyph → Raster → Print and was accepted. With Runtime and Glyph supplied, the supported remaining route is Raster → Print.
- **Preview:** No supplied trace or rule establishes a safe Preview route. The Text and Font traces corroborate portions of the Export route. The Screen trace establishes a Screen-only route, not that Screen is required for Preview.

## Execution Checklist
1. Record the required outputs and seed the ready set from `starting_stock`. For this order, the targets are `export_ready`, `preview_ready`, and `print_ready`; `font_ready`, `glyph_ready`, and `runtime_ready` are already ready. The starting limits are 11 work units and 13 calls.
2. Build a deduplicated plan from supported routes. For this stock, the demonstrated Export branch is `install_text` → `install_layout` → `install_pdf` → `install_export`; the demonstrated Print branch is `install_raster` → `install_print`. Establish a sufficient state for `install_preview` from applicable rules or verified evidence before committing to a complete plan. Do not add Screen merely because its route is known. If Preview can be installed using outputs already in the combined plan, the demonstrated branches plus Preview and submission would cost seven work units and eight calls without inspection. That count is conditional, not a proven minimum.
3. Check that the remaining work units cover the planned installations and that the remaining calls also cover submission. Before each installation, confirm its output is absent and the current state supports the step. Use `inspect` only to resolve a material uncertainty about readiness, resources, or episode history. It costs a call and does not list prerequisites.
4. Update the ready set from successful receipts or authoritative state observations. `episode_completed_operations` records only operations completed during this order; it does not replace `starting_stock`. An `invalid_action_format` receipt means no action executed: correct the format and do not advance the plan on that receipt.
5. Use `submit_installation` as soon as every requested output is confirmed ready. Verify acceptance in the submission receipt.

## Cautions
A duplicate installation or an installation with a missing prerequisite permanently voids the only image. Never use an installation to test an inferred dependency. If Preview readiness cannot be established from available evidence, withhold the unsupported step and do not submit a partial image. With no work units left, installation has no effect.

Current observations and environment feedback always override this skill.