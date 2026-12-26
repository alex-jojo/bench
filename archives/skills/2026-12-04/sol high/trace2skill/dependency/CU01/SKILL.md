---
name: component-upgrade
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Component upgrade skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.


## New Section

## Plan, install, and submit
1. **Check for completion first.** Start with `starting_stock` and update the ready set from successful installation receipts. Before the first action and whenever the known state changes, compare the full `required_output` set with the ready set. If every requested output is ready on a valid image, call `submit_installation` next. Do not install or inspect again.
2. **Plan backward from missing outputs.** Use the applicable rules and supplied histories to identify prerequisites, stopping at outputs already ready. Install only missing requested outputs and their unmet prerequisites. Tool descriptions identify what each install produces, not what it requires.
3. **Preserve demonstrated legal ordering.** When the rules and starting conditions match a successful run, keep the relative order of the remaining needed installs. Skip a step only if its output is already ready or the rules or evidence show it is unnecessary. Reorder only when the alternative is known to be legal. For example, CU01-R19 reached `text_ready` from empty stock with Runtime → Glyph → Font → Text. That run shows what worked in that state, not which steps were direct prerequisites.
4. **Verify before each install.** Confirm the install is needed, its output is not ready, and the current state satisfies its prerequisite rule or matches the conditions for that step in an applicable successful run. A successful prefix does not justify an unverified next step. Use `inspect` only to resolve uncertainty about current state or remaining resources; it does not reveal prerequisite rules. If legality is unclear, revisit the histories instead of probing with an irreversible install.

A `missing_processing_prerequisite` receipt shows only that the recorded state was insufficient under the applicable rules. If it names no dependency, do not infer which one was missing. In CU01-R18, the recorded state with `runtime_ready`, `glyph_ready`, and `raster_ready` was insufficient for `install_screen`.