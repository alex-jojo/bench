---
name: dependency-r01-r19
description: |
  Provisional skill: Plan dictionary handoffs from supplied outputs
---

## Provisional skill: Plan dictionary handoffs from supplied outputs

Start with `starting_stock` and the requested deliverable. Reuse supplied outputs even when `episode_completed_operations` is empty. Don’t treat every missing output as a prerequisite: trace only the processing needed for delivery, and don’t repeat or probe with a single-use operation. Inspect only when it resolves a material uncertainty; it costs a call. Publish only when the deliverable is present.

**What R19 establishes:** With `period_expanded` and `store_expanded` supplied, both inspections (steps 1 and 3) left the worksheet unchanged. `expand_account` succeeded at step 2 and exposed `source_rows`, but earned no required-output credit. All four step rewards were zero. Publishing that worksheet without `dictionary_attached` was rejected and ended the order without voiding the candidate (`task_success: false`). This rules out account expansion alone as sufficient for this handoff, not account expansion as a legal step.

**What to infer, not assume:** R19’s three-call minimum and two new required outputs suggest `index_accounts` → `load_dictionary` → `publish` for the same starting stock. Neither processing call was tried. The trace does not establish whether the index is a prerequisite for loading or a separate publication requirement, nor whether completing the handoff after the extra expansion would have succeeded.
