# Plan Locked-Component Installations from Supplied Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver every requested output on a supplier-locked work image. Reuse supplied and completed outputs, install only the missing components needed for the order, and reserve one call for submission.

## Possible Strategies
Work backward from all requested outputs using applicable prerequisite rules. Stop expanding a branch when its output is already ready. Merge shared missing prerequisites into one plan, then order the installations so that each step's prerequisites are satisfied before it runs. Reorder steps only when the evidence supports the new order.

When the required missing set is fully established, each distinct missing installation takes one call and one work unit, and submission takes one call and no work units. If the rules allow multiple legal routes, compare their deduplicated installation counts. Skip inspection when the initial observation and successful receipts already establish the state.

## Retrieved Lessons
- The Font, Text, and Screen traces show how to reuse ready outputs rather than replay an empty-image route. A successful sequence establishes that its steps worked in the recorded states; it does not prove that every preceding step was necessary or that the sequence was minimal.
- The Export attempt failed with `runtime_ready`, `glyph_ready`, and `raster_ready`. The Preview attempt failed with `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `raster_ready`. These failures show that the recorded states were insufficient. They identify neither the missing prerequisites nor a legal Export–Preview order.
- The Layout trace confirms that Layout installed after Glyph, Font, and Text were added to Runtime-only stock. That is evidence for Layout readiness under the recorded conditions, not evidence that Layout is required for Export or Preview. The successful Print submission illustrates the general rule: submit after the requested output is confirmed, without adding unrelated components.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the current budgets. For this order, both `export_ready` and `preview_ready` are required. The ready set initially contains `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`; do not reinstall them. The order starts with 11 work units and 13 calls.
2. Establish a supported route for both targets before acting. `install_export` produces `export_ready`, and `install_preview` produces `preview_ready`; neither tool description states its prerequisites. The supplied evidence does not establish a safe route for either target from this stock. Use additional applicable rules or matching verified evidence if available; otherwise withhold unverified installations rather than probing the image.
3. For a supported route, count each distinct missing installation once. Verify enough work units for all remaining installations and enough calls for those installations plus submission and any necessary inspection. For this order, two installations plus submission is a lower bound, not a verified three-call plan.
4. Before each proposed install, skip it if its output is already ready. Otherwise proceed only if it is needed by the supported plan, all applicable prerequisites are satisfied, a work unit remains, and the call budget still covers the plan and submission. Update the ready set only after confirmed success; recheck the remaining plan if a receipt differs from expectations.
5. Use `inspect` only when uncertainty about ready outputs, resources, or recorded operations would change the next decision. It costs one call and no work units. `episode_completed_operations` lists successful operations since the order began, so the absence of a supplied component from that list does not mean it is missing.
6. Call `submit_installation` as soon as both required outputs are confirmed ready. Check the submission receipt for acceptance; readiness before submission does not itself complete the order.

## Cautions
A duplicate installation or an installation with an unmet prerequisite permanently voids the only image. With no work units left, an installation has no effect and still costs a call. Inspection is not documented to reveal prerequisite rules. Do not infer them from component names, spare resources, or unexplained failures. An `invalid_action_format` receipt means no action executed; do not advance the plan or mark an output ready on that receipt.

Current observations and environment feedback always override this skill.