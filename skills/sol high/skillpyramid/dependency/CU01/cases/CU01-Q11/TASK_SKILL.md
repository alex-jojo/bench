# Plan a Preview and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit a single supplier-locked work image with both `preview_ready` and `print_ready`, using only the installations needed for those outputs. A duplicate installation or an installation with an unmet prerequisite can permanently void the image.

## Possible Strategies
Work backward from both requested outputs using applicable rules and verified installation outcomes. Treat supplied outputs and confirmed successful installations as already ready. Combine the two paths, count shared missing prerequisites only once, and preserve the supported order. Prefer the shortest route supported by the evidence; a shorter untested route is not a safe substitute.

## Retrieved Lessons
- `dependency-cu01-cu01-r13` verified Runtime → Glyph → Raster → Print and an accepted Print-only submission. Runtime, Glyph, and Raster are all supplied on this image, so the trace supports installing Print without replaying those steps or installing Preview first. It does not establish what Preview needs.
- `dependency-cu01-cu01-r20` and `dependency-cu01-cu01-r17` show successful routes to Text and Screen. On this order those outputs, along with Font, are already supplied. Do not replay the routes that produced them.
- `dependency-cu01-cu01-r08` verified a route to Layout but recorded a failed Preview attempt with Runtime, Glyph, Font, Text, Layout, and Raster ready. That state did not include Screen and is not the current stock. The failure does not show that Layout is required for Preview, that Screen alone resolves the failure, or that Preview is safe from the current stock.
- `dependency-cu01-cu01-r09` verified a route to PDF through a state with Layout ready; it did not show that PDF is needed for either target here. `dependency-cu01-cu01-r02` reinforces planning from supplied stock and treating failed attempts as evidence of an insufficient state, not as identification of the missing prerequisite.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and the current budgets. For this order, Preview and Print are missing; `font_ready`, `glyph_ready`, `raster_ready`, `runtime_ready`, `screen_ready`, and `text_ready` are already ready. The initial budget is 11 work units and 13 calls.
2. Use the verified Print route to support `install_print` when Print is absent and the recorded upstream outputs are ready. Before scheduling `install_preview`, establish an applicable prerequisite rule or a verified successful Preview route that the planned state satisfies. Add Layout, PDF, Export, or any other missing output only if the evidence supports its role in delivering a target. If Preview readiness cannot be established, withhold that installation rather than probing.
3. Count one work unit and one call per planned installation, plus one call for `submit_installation`. The lower bound here is three calls and two work units. That bound is attainable only if both targets can be installed from the supplied stock in a supported order without an extra component or inspection.
4. Before each installation, confirm that its output is absent, its supported prerequisites are ready, and capacity remains for the rest of the plan and submission. Update readiness from the success receipt or confirmed `available_outputs`. Use `inspect` only if state, resources, or episode history are uncertain and the result would change the next decision. It costs one call and no work units; it does not reveal prerequisite rules. Its `episode_completed_operations` omits supplier work, so a supplied output need not appear there.
5. As soon as both `preview_ready` and `print_ready` are confirmed, call `submit_installation` and check the receipt for acceptance. Do not install anything else or inspect again if the receipts already establish readiness.

## Cautions
A successful trace establishes that its recorded state was sufficient, not that all earlier outputs were necessary or that the steps can be reversed. Do not infer prerequisites from tool names, listing order, or a failure that does not name the missing prerequisite. The supplied evidence supports Print but does not establish a complete safe Preview route. An `invalid_action_format` receipt means no action executed; do not mark the output ready. With no work units left, an installation has no effect.

Current observations and environment feedback always override this skill.