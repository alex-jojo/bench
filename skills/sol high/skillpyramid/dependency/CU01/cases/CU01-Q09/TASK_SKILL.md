# Plan a Stock-Aware Workstation Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver every output in `required_output` on the single work image, then submit it. Preserve the image by checking each installation’s prerequisites before acting and never reinstalling an output that is already ready.

## Possible Strategies
Work backward from the missing requested outputs using applicable prerequisite rules or verified routes. Stop at outputs already ready, merge shared work, and schedule each distinct missing installation once. Prefer the shortest plan supported by the evidence, not the shortest sequence that might work.

For the Export, Preview, and Print order, Export is supplied. The verified Print route reduces to Raster → Print because Runtime and Glyph are supplied. Establish a supported Preview route before committing to the full plan, and count Raster only once if that route also needs it.

## Retrieved Lessons
- `dependency-cu01-cu01-r13` verified Runtime → Glyph → Raster → Print from empty stock and an accepted Print submission. This supports installing Raster and then Print with Runtime and Glyph supplied, but it does not prove Raster is necessary or that this is the shortest Print route.
- The Text, Layout, and PDF routes show how to reuse supplied outputs and avoid replaying unrelated installations. A successful sequence establishes that its starting state and order were sufficient; it does not identify every direct prerequisite.
- `dependency-cu01-cu01-r08` recorded a fatal Preview attempt with Runtime, Glyph, Font, Text, Layout, and Raster ready. That state was insufficient, but the failure did not identify what was missing or prove that Raster was necessary. The present stock also has PDF and Export; the failure does not establish whether those additions suffice.
- `dependency-cu01-cu01-r17` verified a route to Screen, not a route from Screen to Preview. Do not add Screen on that basis alone.

## Execution Checklist
1. Build the ready set from `starting_stock` and confirmed current receipts. In this order, `export_ready`, `font_ready`, `glyph_ready`, `layout_ready`, `pdf_ready`, `runtime_ready`, and `text_ready` are supplied. Only `preview_ready` and `print_ready` are missing among the requested outputs.
2. Use an applicable rule or a verified route with applicable starting conditions to establish when `install_preview` is legal. Do not assume Preview needs Screen or Raster, or that it can run before Print. If its legality remains unverified, withhold the installation rather than testing it on the only image.
3. Merge the supported routes and check the budgets. For the known Print route, use `install_raster` if Raster is still missing, confirm `raster_ready`, then use `install_print` if Print is still missing. If stronger evidence establishes a shorter legal route, use it. This order starts with 11 work units and 13 calls. A plan with *n* distinct missing installations needs *n* work units and at least *n* + 1 calls, plus any necessary inspections.
4. Before each installation, verify that its output is absent, all prerequisites for the supported route are ready, and enough resources remain to complete and submit the order. After each call, confirm success before counting the output as ready. Use `inspect` only to resolve uncertainty about readiness, resources, or recorded operations; it costs a call and is not documented to disclose prerequisites.
5. Once `export_ready`, `preview_ready`, and `print_ready` are all confirmed, call `submit_installation` and check the acceptance receipt. Do not make extra installations or submit an incomplete image.

## Cautions
Tool descriptions name produced outputs, not prerequisites. The `episode_completed_operations` log excludes supplier installations; absence from that log does not contradict `starting_stock`. Reorder steps only when their independence is established. A duplicate or premature installation permanently voids the image, and an installation with no work units left has no effect. An `invalid_action_format` receipt means no action executed; do not advance the ready set.

Current observations and environment feedback always override this skill.