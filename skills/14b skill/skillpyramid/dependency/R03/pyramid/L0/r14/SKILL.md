---
name: dependency-r03-r14
description: |
  Provisional Skill: Expansion Order and Dictionary Timing
---

### Provisional Skill: Expansion Order and Dictionary Timing

**Supported Rules:**
- **Expansion Prerequisite:** Expanding store, account, and period groups (`expand_store`, `expand_account`, `expand_period`) must occur before attempting to map lines (`map_lines`) or load the dictionary (`load_dictionary`). This ensures structural readiness for subsequent processing steps.
- **Dictionary Attachment Check:** The `load_dictionary` tool should only be invoked if `dictionary_attached` is not already present in `available_outputs`, as redundant attachment voids the candidate.

**Applicability:**
- Observed in trajectory **R14**: Attempting `load_dictionary` after `expand_store` (but before `map_lines`) triggered a void because `dictionary_attached` was already present. The required output `source_rows` was never generated due to missing `map_lines` execution.

**Unresolved Cases:**
- **Untested Possibility:** Could `map_lines` succeed without prior `expand_account` or `expand_period`? (Not tested in R14; evidence only rules out premature `load_dictionary`.)
- **Alternative Explanation:** The failure in R14 might also stem from insufficient work units to complete all required steps (only 7 units allocated, with 4 calls used).

**Key Observations:**
- `load_dictionary` fails if `dictionary_attached` is already present (R14 step 4).
- `source_rows` requires `map_lines`, which depends on expanded groups (`store_expanded`, `account_expanded`, `period_expanded`). These were not all completed in R14.
