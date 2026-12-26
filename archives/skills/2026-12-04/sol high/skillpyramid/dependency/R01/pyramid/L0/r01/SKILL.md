---
name: dependency-r01-r01
description: |
  Provisional skill: Publish a period-key handoff with only the required expansion
---

# Provisional skill: Publish a period-key handoff with only the required expansion

Use `starting_stock` and the requested output to plan the fewest calls. If `period_expanded` is already supplied and satisfies the order, publish without repeating the expansion. If it is missing and period is the exposed outermost group, call `expand_period`, then `publish`. Skip inspection when the supplied state and processing receipt already establish what you need.

**Evidence (R01):** Step 1 inspected a worksheet containing only `base_worksheet`. Step 2 applied `expand_period`, added `period_expanded`, spent one work unit, and earned reward `1`. Step 3 inspected without changing the worksheet and earned reward `0`. Step 4 earned reward `1` with `publication_accepted`; `terminal.task_success` was `true`. The terminal minimum was two calls versus four taken, so the inspections added calls without contributing to the deliverable.

**Scope:** R01 rules out a need for `source_rows`, another expansion, indexing, dictionary loading, mapping, or aggregation for this recorded handoff. It does not show that an alternative expansion order would work, or that period is exposed on every base worksheet. A different layout may require opening another outer group first. Check prerequisites before processing: repeating a supplied or completed operation, or applying one with a missing prerequisite, voids the candidate.
