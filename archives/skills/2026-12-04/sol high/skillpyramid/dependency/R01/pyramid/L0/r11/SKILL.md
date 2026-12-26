---
name: dependency-r01-r11
description: |
  Provisional skill: Expand only the exposed group
---

## Provisional skill: Expand only the exposed group

Plan from `starting_stock` and the requested output. Reuse supplied outputs, open groups from the outside in, and skip processing that does not serve the deliverable. Don’t use processing calls to probe prerequisites: a missing prerequisite or a repeated operation voids the candidate. Inspect only if it can resolve an uncertainty; it costs a call even though it uses no work unit. Publish once the worksheet meets the request, and verify acceptance via `terminal.task_success`.

**Evidence — R11, store handoff.** Step 1 confirmed only `base_worksheet` and did not reveal the group order. Steps 2–3 successfully created `account_index` and `dictionary_attached`, but neither counted toward the required outputs. Step 4’s `expand_store` irreversibly voided the candidate despite five work units remaining before the call. This rules out indexing then loading the dictionary as sufficient preparation in that state; it does not make either operation invalid in general.

R11 reports a three-call minimum and two new required outputs, ruling out a successful two-call `expand_store` → `publish` shortcut for this order. Opening the exposed outer group before expanding store is the likely route, but neither `expand_account` nor `expand_period` was tested, and `expand_store` was not tried on untouched starting stock. No publication was accepted.
