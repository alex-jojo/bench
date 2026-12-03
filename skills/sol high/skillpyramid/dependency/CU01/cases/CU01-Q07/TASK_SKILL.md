# Plan Locked Export and Print Installations

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver one work image with both `export_ready` and `print_ready`. Reuse supplied and completed outputs, install shared components only once, and reserve a call for submission.

## Possible Strategies
Work backward from both requested outputs. If the current order provides explicit prerequisite rules, use them to identify and order only the missing components. Otherwise, merge the verified Export and Print routes, preserving the relative order within each. Skip outputs already ready, and do not remove an unverified prerequisite just to save a call.

## Retrieved Lessons
- `dependency-cu01-cu01-r01` verified Runtime → Glyph → Font → Text → Layout → PDF → Export from empty stock. `dependency-cu01-cu01-r13` verified Runtime → Glyph → Raster → Print from empty stock. Both routes begin with Runtime and Glyph, so install that prefix only once.
- `dependency-cu01-cu01-r02` recorded Export voiding the image when only Runtime, Glyph, and Raster were ready. The Print branch is not a shortcut to Export, and the failure did not identify the missing prerequisite.
- `dependency-cu01-cu01-r06` supports reusing stock and stopping installations once the requested outputs are ready. The Screen and Layout traces in `dependency-cu01-cu01-r17` and `dependency-cu01-cu01-r07` do not establish new prerequisites for Export or Print.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the remaining work units and calls. For the recorded order, both targets are required, no components are ready, and the budget is 11 work units and 13 calls.
2. From empty stock, a merged order that preserves both verified routes is `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout` → `install_pdf` → `install_export` → `install_raster` → `install_print`. This plan uses nine installations and ten calls including submission, without inspection. It fits the budget; the traces do not prove that nine installations are strictly necessary.
3. Before each installation, skip it if its output is already ready. Otherwise, proceed only if the current ready outputs satisfy the applicable rules or include the successful prerequisite state from the verified route. Check that work units remain and that the remaining plan leaves one call for submission. Update readiness only after a successful receipt confirms the named output.
4. Use `inspect` only when uncertainty about readiness or resources could change the next action. It costs one call and no work units. `available_outputs` includes supplied outputs; `episode_completed_operations` lists only successful operations in the current order. Neither field reveals the prerequisite graph.
5. As soon as both `export_ready` and `print_ready` are confirmed, call `submit_installation`. An accepted submission confirms delivery.

## Cautions
A successful route establishes a sufficient order, not a chain of direct dependencies or a proven global minimum. The merged order is inferred from the two routes, not a separately verified run. Do not add Preview or Screen to this plan or spend spare calls probing prerequisites.

Installing a ready component or installing with a missing prerequisite can permanently void the only image. An installation with no work units left has no effect. An `invalid_action_format` receipt means no action executed: leave readiness unchanged and correct the format before attempting another action. Never submit with only one target ready.

Current observations and environment feedback always override this skill.