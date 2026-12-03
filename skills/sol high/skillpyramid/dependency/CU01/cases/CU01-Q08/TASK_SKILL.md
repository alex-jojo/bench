# Plan Locked Installations from Supplied Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver every requested output on the only work image. Reuse ready outputs, install only missing components needed for delivery, and reserve a call for submission.

## Possible Strategies
Work backward from all requested outputs. Use applicable prerequisite rules or demonstrated sufficient states to identify missing prerequisites. Treat supplied and confirmed outputs as satisfied, merge shared prerequisites into one plan, and order the remaining installations accordingly. Reorder steps only when the evidence supports doing so.

For the Export-and-Print order, both `export_ready` and `print_ready` are missing. The image already contains `font_ready`, `glyph_ready`, `layout_ready`, `raster_ready`, `runtime_ready`, and `text_ready`. The supplied Runtime, Glyph, and Raster outputs cover the demonstrated Print route. Export still needs a supported prerequisite check.

## Retrieved Lessons
- The verified Print run installed Runtime, Glyph, Raster, then Print and was accepted on submission. That state was sufficient for Print without any other component. Reuse the three supplied outputs rather than replaying their installations.
- Export failed with only Runtime, Glyph, and Raster ready. That failure did not identify the missing prerequisite. It neither confirms nor rules out Export from the current six-output stock, and the evidence does not establish that Print is required for Export or that the two can be installed in either order.
- The Text, Layout, and Screen runs show why routes from leaner stock are evidence, not scripts. Text and Layout are already ready here, and no evidence supplied for this order establishes Screen as necessary.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the latest confirmed state. Use `available_outputs` when supplied by the environment. `episode_completed_operations` records successes in this episode only; a supplied component is ready even if it does not appear there.
2. Before each proposed installation, check that its output is missing, that it is needed for the order, that its prerequisites are supported and ready, and that a work unit and enough calls remain. Use `install_print` when the demonstrated Print setup is ready and the planned order is supported. Use `install_export` only when applicable rules or a successful trace establish that its pre-installation state is sufficient. If Export’s prerequisites remain unresolved, withhold that installation rather than guessing.
3. Budget one work unit and one call per missing installation, plus one call for `submit_installation`. For this order, two installations plus submission is the three-call lower bound, achievable only if both installs are supported without additional components or inspection. The initial budget is 11 work units and 13 calls.
4. Update readiness only after confirmed success. Use `inspect` only if uncertainty about current outputs, operation history, or resources affects the next decision. It costs one call and no work units; it does not provide prerequisite rules.
5. Once both `export_ready` and `print_ready` are confirmed, call `submit_installation` without another inspection or installation. Verify acceptance from the submission receipt.

## Cautions
A duplicate or premature installation permanently voids the image. Never probe an unknown dependency by attempting an installation. Tool descriptions identify outputs, not prerequisites, and a successful route proves sufficiency rather than necessity. With no work units left, an installation has no effect. An `invalid_action_format` receipt means no action executed; do not mark its output ready.

Current observations and environment feedback always override this skill.