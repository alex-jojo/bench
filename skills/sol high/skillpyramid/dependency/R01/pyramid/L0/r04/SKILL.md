---
name: dependency-r01-r04
description: |
  Provisional skill: Dictionary-only handoff
---

## Provisional skill: Dictionary-only handoff

For a handoff that requires `dictionary_attached`, check the supplied stock and compute only what is missing. With R04’s starting stock (`base_worksheet` and `account_index`) and sufficient work units, use `load_dictionary` → `publish`. Reuse the supplied index; don’t rerun its producer. Skip inspection when the starting stock and processing receipt already establish readiness: inspection uses a call even though it costs no work units.

**Evidence (R04):** The first inspection confirmed the supplied stock. `load_dictionary` added `dictionary_attached` and used one work unit (reward +1). The second inspection confirmed the output without changing the worksheet; both inspections earned 0. Publication was accepted (reward +1, `terminal.task_success: true`). The terminal record gives a two-call minimum versus four actual calls, ruling out either inspection as necessary for this order.

**Scope:** Loading and publication succeeded without expanded groups, `source_rows`, mapped rows, or totals, so none was necessary under R04’s conditions. Because `account_index` was already present, R04 does not establish whether the index was a prerequisite or merely incidental. Reassess prerequisites if the stock or deliverable differs.
