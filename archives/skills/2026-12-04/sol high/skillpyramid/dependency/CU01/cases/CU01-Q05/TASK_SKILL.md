# Plan Shared Installation Dependencies

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver every requested output on a single work image. Install only missing components needed for delivery, and reserve one call to submit the image once all targets are confirmed ready.

## Possible Strategies
Work backward from each target using applicable prerequisite rules or verified successful routes. Reuse supplied and completed outputs, merge shared steps, and preserve the demonstrated order unless the rules establish that steps can be reordered. Compare supported plans by their number of distinct missing installations, plus any necessary inspection and one submission call. A successful route shows what was sufficient, not which steps were strictly necessary or whether the route was shortest.

## Retrieved Lessons
- `dependency-cu01-cu01-r13` verified Runtime → Glyph → Raster → Print from empty stock, followed by accepted Print-only submission. With Runtime and Glyph already ready, this supports Raster before Print without repeating the prefix. It does not prove that Raster is a direct prerequisite or that this is the shortest possible route.
- `dependency-cu01-cu01-r20`, `dependency-cu01-cu01-r03`, and `dependency-cu01-cu01-r17` show how to reuse stock when adapting a demonstrated Text, Font, or Screen route. They do not establish that any of those routes belongs in the Preview plan.
- `dependency-cu01-cu01-r08` confirmed Layout, but a later Preview attempt voided the image despite Runtime, Glyph, Font, Text, Layout, and Raster being ready. That state was insufficient; the failure did not identify what was missing. `dependency-cu01-cu01-r09` verified a PDF-only route, not a relationship between PDF and Preview.

## Execution Checklist
1. Read the target set, starting stock, and budgets. For this order, both `preview_ready` and `print_ready` are required; `font_ready`, `glyph_ready`, and `runtime_ready` are supplied. Start with 11 work units and 13 calls. Do not reinstall any supplied component.
2. Plan both branches before committing to installations. For Print, the supported remaining sequence is `install_raster`, then `install_print` after `raster_ready` is confirmed. This branch contributes two installation calls and two work units from the supplied stock; count Raster only once if it also appears in a verified Preview route. The supplied evidence does not establish a legal Preview route. Withhold `install_preview` unless applicable rules or a verified route establish that the current state supports it.
3. Check that the merged plan fits both budgets: one work unit and one call per installation, plus one call for submission and any necessary inspection calls. Use `inspect` only to resolve uncertainty about current outputs or resources. It reports `available_outputs` and successful operations from this episode, not prerequisite rules. Supplied outputs can be ready without appearing in that operations list.
4. Before each installation, verify that its output is absent, its prerequisites are supported by the current state, and the budgets allow the action. Update the ready set from successful receipts. An `invalid_action_format` receipt means no action executed; do not mark the output ready or assume the call budget is unchanged.
5. Once both `preview_ready` and `print_ready` are confirmed, call `submit_installation` and check the receipt for acceptance. Do not inspect again if readiness is already confirmed, and do not submit a partial image.

## Cautions
Never test a prerequisite by attempting an installation. A duplicate installation or a missing-prerequisite attempt can permanently void the only image, and an installation has no effect when no work units remain. Tool names identify outputs, not prerequisites. Do not add Screen, Layout, PDF, Text, or another component merely because it appears in a related route. If Preview remains unsupported, treat the order as unresolved rather than guessing or claiming completion.

Current observations and environment feedback always override this skill.