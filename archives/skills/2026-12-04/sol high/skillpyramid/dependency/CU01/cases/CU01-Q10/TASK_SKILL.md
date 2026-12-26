# Plan Preview Installation from Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver an accepted work image with `preview_ready`, reusing supplied and completed outputs and installing only what the order requires.

## Possible Strategies
Work backward from `preview_ready` using applicable prerequisite rules or a verified route that applies to the current image. When an output is already ready, do not plan to install its producer or rebuild its prerequisites. Deduplicate missing prerequisites shared across branches and order the remaining installations so each is legal when attempted.

If Preview is already ready, submission is the only call needed. If Preview is missing but all its prerequisites are confirmed ready, `install_preview` followed by `submit_installation` is the two-call minimum. Otherwise, compare supported routes by the number of distinct missing installations and reserve one call for submission. Keep the plan conditional if the evidence does not establish a safe route.

## Retrieved Lessons
- `dependency-cu01-cu01-r20`, `dependency-cu01-cu01-r07`, `dependency-cu01-cu01-r09`, and `dependency-cu01-cu01-r01` show successful routes to Text, Layout, PDF, and Export. A successful route demonstrates that its starting state and order were sufficient, not that every preceding component was necessary. Do not replay those routes for outputs already supplied, or infer Preview requirements from them.
- `dependency-cu01-cu01-r17` verifies a Screen-only route, not a Screen-to-Preview dependency. Install Screen only if evidence places it on the required route.
- `dependency-cu01-cu01-r08` records a failed Preview attempt with Runtime, Glyph, Font, Text, Layout, and Raster ready. That set was insufficient. The failure neither identifies the missing prerequisite nor establishes that Raster is required.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and any current receipts. For the supplied order, Preview is the sole target. Export, Font, Glyph, Layout, PDF, Runtime, and Text are already ready; Preview, Print, Raster, and Screen are absent. The initial budget is 11 work units and 13 calls. Absence does not make an output a prerequisite.
2. Establish which, if any, missing outputs must precede `install_preview`. For each planned installation, confirm that its named output will still be missing and that all established prerequisites will be ready at that point. Budget one work unit and one call per installation, plus one call for `submit_installation`.
3. Use `inspect` only if uncertainty about `available_outputs`, resources, or successful operation history affects the next decision. It costs a call but no work units. `episode_completed_operations` covers only this work order; supplied outputs need not appear there. Inspection is not documented as revealing prerequisite rules.
4. Execute only supported installations. After each receipt, confirm the expected output before relying on it. An `invalid_action_format` receipt means no action executed; do not add the output to the ready set.
5. Once `preview_ready` is confirmed, call `submit_installation` without extra installs or redundant inspection. Verify acceptance from the submission receipt.

## Cautions
A duplicate installation or an attempt with an unmet prerequisite permanently voids the only image. Do not use installations to probe dependencies. The supplied stock differs from the failed Preview trace: it includes PDF and Export but lacks Raster. That comparison does not establish whether Preview can be installed directly or whether Print, Raster, or Screen is needed. Withhold any installation whose legality is not established, rather than treating spare calls or work units as permission to guess.

Current observations and environment feedback always override this skill.