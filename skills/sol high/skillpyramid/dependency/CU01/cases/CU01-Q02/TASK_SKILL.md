# Plan Export from Supplied Stock

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the single work image with `export_ready` confirmed. Reuse supplied and completed outputs, preserve the image, and minimize calls including submission.

## Possible Strategies
Work backward from `export_ready` using applicable prerequisite rules or a verified route that matches the current image. Stop expanding a prerequisite branch when its output is already ready. Count shared missing prerequisites once and order installations so each step’s prerequisites are satisfied before it runs. Reorder steps only when the evidence supports their independence.

A successful trace establishes that its recorded state and sequence worked, not that every preceding step was necessary. A failed trace establishes that its recorded state was insufficient, not which prerequisite was missing.

## Retrieved Lessons
- `dependency-cu01-cu01-r02`: Export failed after Runtime, Glyph, and Raster were ready. This rules out that recorded state and sequence as a sufficient route; it neither identifies the missing prerequisite nor establishes Raster as an Export requirement.
- `dependency-cu01-cu01-r20`, `dependency-cu01-cu01-r03`, and `dependency-cu01-cu01-r19`: Reuse supplied Font and Text outputs rather than replaying their routes. Those routes do not establish Export dependencies. The PDF failure with Runtime, Glyph, Font, and Text ready likewise identifies no missing prerequisite and does not make PDF part of the Export plan.
- `dependency-cu01-cu01-r17` and `dependency-cu01-cu01-r13`: The verified Screen and Print routes establish sufficiency for their own targets only. Even when a route overlaps with supplied stock, that does not establish that its remaining steps are needed for Export.

## Execution Checklist
1. Read `required_output`, `starting_stock`, and both budgets. For this order, `export_ready` is the sole target. The ready set starts with `font_ready`, `glyph_ready`, `runtime_ready`, and `text_ready`; no other listed installations were performed by the supplier. Do not reinstall those four components.
2. Resolve the missing Export route before acting. Action descriptions map installations to outputs but do not list prerequisites. The supplied evidence does not verify an Export route from this stock. Use any additional applicable rules or verified route evidence if available; do not assume that Export is immediately legal or add an installation merely because it succeeded for another target.
3. Budget one work unit and one call per planned missing installation, plus one call for `submit_installation`. This order starts with 11 work units and 13 calls. Use `inspect` only to resolve uncertainty about live outputs, remaining resources, or episode history. It costs a call but no work unit and does not reveal the prerequisite graph. `episode_completed_operations` records only successful operations during this order; account for supplier work separately from `starting_stock`.
4. Before each installation, confirm that its output is still missing, it is needed for the supported route, its prerequisites are satisfied, and enough resources remain. Update the ready set only after confirmed success. An `invalid_action_format` receipt means no action executed; correct the format without assuming any output became ready.
5. Use `install_export` only when the supported readiness checks pass. Once `export_ready` is confirmed, call `submit_installation` without an extra inspection if the state is clear. Check the submission receipt for acceptance.

## Cautions
A duplicate installation or an installation with a missing prerequisite permanently voids the only image. An installation with no work units remaining has no effect. Do not use installation attempts as probes, infer prerequisites from names or trace order alone, or submit before the requested output is ready. If the evidence does not support a legal next step, keep the image intact rather than guessing.

Current observations and environment feedback always override this skill.